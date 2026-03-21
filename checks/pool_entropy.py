import math
import string

entropy = 1.0 

password = input("Enter Password: ")
def pool_calculate(password):
    lower = False
    upper = False
    digit = False
    symbol = False

    pool = 0
    length = len(password)
    punctuation = string.punctuation 

    for char in password:
        if lower != True: lower = char.islower()
        if upper != True: upper = char.isupper()
        if digit != True: digit = char.isdigit()
        if symbol != True: 
            if char in punctuation: symbol = True

    if lower == True: pool = pool + 26
    if upper == True: pool = pool + 26
    if digit == True: pool = pool + 10
    if symbol == True: pool = pool + 32

    return length * math.log(pool, 2)

print(f"Entropy in bits: {round(pool_calculate(password), 3)} bits")