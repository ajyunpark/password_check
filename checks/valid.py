#checks if password is valid

def check_min(password):
    length = len(password)

    if length < 8: return False

def check_max(password):
    length = len(password)

    if length > 64: return False

def check_space(password):
    for char in password:
        if char == " ":
            return False
    return True

