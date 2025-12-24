def add_setting(settings: dict, setting: tuple):
    key = setting[0].lower()
    value = setting[1].lower()

    if key in settings.keys():
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    else:
        settings[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!"

def update_setting(settings: dict, setting: tuple):
    key = setting[0].lower()
    value = setting[1].lower()

    if key in settings.keys():
        settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."
    
def delete_setting(settings: dict, setting_key: tuple):
    key = setting_key.lower()

    if key in settings.keys():
        settings.pop(key)
        return f"Setting '{key}' deleted successfully!"
    else:
        return f"Setting not found!"

def view_settings(settings: dict):
    if not settings:
        return "No settings available."
    else:
        message = "Current User Settings:\n"

    if len(settings) > 1:
            message += '\n'.join([f'{key.capitalize()}: {value}' for key, value in settings.items()])
    else:
        key = list(settings.keys())[0]
        value = list(settings.values())[0]
        message += f'{key.capitalize()}: {value}'

    message += '\n'
    
    return message
    
test_settings = {
    'theme': 'dark', 
    'notifications': 'enabled',
    'volume': 'high'
}


print(
view_settings( 
    test_settings
    )
)
