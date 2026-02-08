def validate_non_empty_input(value, field_name):
    if not value or not value.strip():
        raise ValueError(f'{field_name} cannot be empty.')
    
    return value.strip() 

def validate_roll(roll):
    if not roll or not roll.strip():
        raise ValueError('Roll number cannot be empty.')
    
    if not roll.strip().isdigit():
        raise ValueError('Roll number must be an integer.')
    
    return int(roll.strip())

def validate_name(name):
    if name.isdigit():
        raise ValueError('Name cannot be a number.')
    
    return name