PASSWORD ANALYZER

This is a python-based password analysis tool that checks the strength and security of a password. Built by Andrew Park

FEATURES:
*Breach Check - Uses the HaveIBeenPwned API with k-anonymity to check if your password has been in a data breach without sending your actual password to any server

*Pool Entropy - Calculates the total entropy of your password in bits based on the chaaracter pool used

*Shannon Entropy - Calculates the average entropy per character to measure reandomness

*Validation - Checks for minimum/maximum length and invalid characters like spaces


How to run:

Command Line Interface-  python analyzer.py

Web App(Streamlit) -  "streamlit run app.py" or "python -m streamlit run app.py" if streamlit is not recognized

Installation

1. Clone the repository:
    - git clone https://github.com/ajyunpark/password_check.git
    - cd password_check

2. Install dependencies -pip install -r requirements.txt

## Project Structure
```
password_check/
├── analyzer.py          # CLI entry point
├── app.py               # Streamlit web app
├── requirements.txt     # Project dependencies
└── checks/
    ├── __init__.py
    ├── pwnedpasswords.py   # HaveIBeenPwned API breach check
    ├── pool_entropy.py     # Pool entropy calculation
    ├── shannon_entropy.py  # Shannon entropy calculation
    └── valid.py            # Password validation checks
```

How K-Anonymity Works:

This project utilizes k-anonymity to safely check passwords against breach databases:
1. The password is hashed using SHA-1
2. Only the first 5 characters of the hash are sent to the API
3. The API returns all hashes that start with those 5 characters
4. The full hash is check locally so the password never leaves your local machine


This project was built with:
1. Python
2. Streamlit
3. HaveIBeenPwned API
4. Requests

## What I Learned

- How to structure a Python project with multiple modules and packages
- How to make API calls in Python using the `requests` library
- How k-anonymity works and how to implement it securely
- How to use Git and GitHub to version control a project
- How to build a web app from a CLI using Streamlit
- How to calculate password entropy (pool and Shannon)
