import math

password = input("Enter a password: ")

def calculate_entropy(password):
    entropy = 0.0
    length = len(password)
    key_map = {}
    for char in password:
        if char in key_map:
            key_map[char] += 1
        else:
            key_map[char] = 1
    
    for count in key_map.values():
        probability = count/length
        entropy = entropy + (probability * math.log(probability, 2))
    
    return entropy * -1

    
print(f"Your password has an average entropy of {round(calculate_entropy(password), 3)} bits per character")

    

