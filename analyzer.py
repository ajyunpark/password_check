from checks import *
from colorama import Fore, Style


print("=" * 50)
print("        PASSWORD ANALYZER")
print("=" * 50)
print("This is a simple password analyzer. Test to see how secure you are!")
password = input("Enter a password to analyze: ")

if  check_max(password):
    print("Password is too long! Please keep it under 64 characters")
    exit()

if  check_min(password):
    print("Password is too short! I recommend a longer password to be safe!")
    exit()

if  check_space(password):
    print("Invalid password! Remove all spaces!")
    exit()

count = pwned_check(password)
if count == 0:
    print("Your password is safe! It has never been compromised!")
else:
    print(f"Your password has been compromised {count} time! I recommend a different password")

print(f"Entropy in bits: {round(pool_calculate(password), 3)} bits")
print(f"Your password has an average entropy of {round(shannon_calculate(password), 3)} bits per character")
exit()