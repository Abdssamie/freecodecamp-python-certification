"""
This module contains the Category class and create_spend_chart function
for the FreeCodeCamp 'Budget App' project.
"""

import math

class Category:
    """
    Instantiates objects based on different budget categories like food, clothing, and entertainment.
    """

    def __init__(self, name: str):
        """
        Initialize the category with a name and an empty ledger.
        """
        self.name = name
        self.ledger: list = []
    
    def deposit(self, amount, description: str = None):
        """
        A deposit method that accepts an amount and description.
        If no description is given, it defaults to an empty string.
        The method appends an object to the ledger list in the form of {"amount": amount, "description": description}.
        """
        self.ledger.append({'amount': amount, 'description': description or ''})

    def withdraw(self, amount, description: str = None):
        """
        A withdraw method that is similar to the deposit method, but the amount passed in should be stored in the ledger as a negative number.
        If there are not enough funds, nothing should be added to the ledger.
        This method should return True if the withdrawal took place, and False otherwise.
        """
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description or ''})
            return True
        else:
            return False

    def get_balance(self):
        """
        Returns the current balance of the budget category based on the deposits and withdrawals that have occurred.
        """
        return sum([element["amount"] for element in self.ledger])
    
    def transfer(self, amount, destination):
        """
        Accepts an amount and another budget category as arguments.
        The method should add a withdrawal with the amount and the description "Transfer to [Destination Budget Category]".
        The method should then add a deposit to the other budget category with the amount and the description "Transfer from [Source Budget Category]".
        If there are not enough funds, nothing should be added to either ledgers.
        This method should return True if the transfer took place, and False otherwise.
        """
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {destination.name}")
            destination.deposit(amount, f"Transfer from {self.name}")
            return True
        else:
            return False

    def check_funds(self, amount):
        """
        Accepts an amount as an argument.
        It returns False if the amount is greater than the balance of the budget category and returns True otherwise.
        This method should be used by both the withdraw method and transfer method.
        """
        return self.get_balance() >= amount

    def __str__(self):
        """
        Returns a string representation of the object.
        - Title line centered in 30 chars with * padding.
        - List of items in the ledger. Description first 23 chars, amount right aligned.
        - Total balance.
        """
        message = self.name.center(30, '*')
        message += '\n'

        for element in self.ledger:
            description = element['description'][:23]
            amount = element['amount']
            message += f"{description:<23}{amount:>7.2f}\n"
        
        message += f"Total: {self.get_balance():.2f}"
        
        return message

def create_spend_chart(categories):
    """
    Takes a list of categories as an argument.
    It should return a string that is a bar chart.
    """
    output = "Percentage spent by category\n"
    amount_per_categ = {}
    total_spent = 0

    # Calculate total spent per category and overall total
    for category in categories:
        category_total_spent = 0

        for element in category.ledger:
            if element['amount'] < 0:
                category_total_spent += -element['amount']
        
        amount_per_categ[category.name] = category_total_spent
        total_spent += category_total_spent

    # Calculate percentage spent for each category
    # The requirement asks for rounding down to the nearest 10
    percentage_per_categ = { 
        category_name: int(math.floor((amount/total_spent*10))*10) 
        for category_name, amount in amount_per_categ.items() 
    }

    # Prepare the bar chart lines
    output_lines = {}

    # Make the beginnings of the percentage lines (Y-axis)
    max_len = max([len(cat.name) for cat in categories])

    for i in range(0, 110, 10):
        output_lines[i] = f'{i:>3}| '
    
    # Create the horizontal separator line
    seperator = f"    {'-' * (3 * len(categories) + 1)}\n"

    categories_lines = [] 

    # Handle the vertical categories lines (filling the 'o's)
    for idx, category in enumerate(categories):
        category_name = category.name
        for percent in range(0, 110, 10):
            if percentage_per_categ[category_name] >= percent:
                output_lines[percent] += 'o  '
            else:
                output_lines[percent] += '   '

        # Handle the vertical text for category names
        for i in range(len(category_name)):
            if i < len(categories_lines):
                padding = 5 + idx*3
                line_to_mod = f"{categories_lines[i]:<{padding}}"
                categories_lines[i] = line_to_mod + f'{category_name[i]}  '
            else:
                categories_lines.append(f"     {'   '*idx}{category_name[i]}  ")

    
    max_line_len = 5 + len(categories)*3
    # print(f"max_line_len: {max_line_len}") # Debug print removed for clean output
    categories_lines = [f'{line:<{max_line_len}}' for line in categories_lines]    

    # Extract percentage lines as a sorted list (100 down to 0)
    sorted_output_lines_dict = dict(sorted(output_lines.items(), reverse=True))

    # Convert to list for final assembly
    output_lines_list = list(sorted_output_lines_dict.values())
    output_lines_list = [f'{line:<{max_line_len}}' for line in output_lines_list]  
    
    output += '\n'.join(output_lines_list)
    output += '\n'

    # Assemble the final string
    output += seperator
    output += '\n'.join(categories_lines)
    return output
