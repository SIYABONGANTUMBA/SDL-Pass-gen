# Import external libraries

import secrets
import string

# Variables and constants 
alphabet = None
password = None

def password_generator(length=8):
    # Variable
    alphabet = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(alphabet)for _ in range(length))

    return password

print(f"Here is your password: {password_generator()}")