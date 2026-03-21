#checks if password is valid

def check_min(password):
    length = len(password)

    if length < 8: return True
    else: return False

def check_max(password):
    length = len(password)

    if length > 64: return True
    else: return False

def check_space(password):
    for char in password:
        if char == " ":
            return True
    return False

