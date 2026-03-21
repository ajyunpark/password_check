import requests
import hashlib


def pwned_check(password):
    
    #SHA-1 Hash password
    sha1 = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()

    prefix = sha1[:5]
    suffix = sha1[5:]

    #send prefix to api
    
    response = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}")

    if response.status_code != 200:
        raise RuntimeError(f"API error: {response.status_code}")
        
    
    hashes = response.text.splitlines()

    for line in hashes:
        returned_suffix, count = line.split(":")
        if returned_suffix == suffix:
            return int(count)
        
    return 0 #not found in breach



