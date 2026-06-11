import random
import string
def check_strength(password):
    has_upper=any(char.isupper() for char in password)
    has_lower=any(char.islower() for char in password)
    has_symbols=any(char in string.punctuation for char in password)
    has_digits=any(char.isdigit() for char in password)
    if len(password)<8:
        return "Weak"
    elif len(password)>=12 and has_upper and has_lower and has_symbols and has_digits:
        return "Strong"
    else:
        return "Medium"
try:
    length=int(input("Enter password length : "))
except ValueError:
    print("Enter a valid number!")
    length=int(input("Enter password length : "))
characters=''
if input("Include uppercase letters? (y/n) :").lower()=='y':
    characters+=string.ascii_uppercase
if input("Include lowercase letters? (y/n) :").lower()=='y':
    characters+=string.ascii_lowercase
if input("Include symbols? (y/n) : ").lower()=='y':
    characters+=string.punctuation
if input("Inlcude digits? (y/n) : ").lower()=='y':
    characters+=string.digits

password=''
if not characters:
    print("Please select atleast one category.")
else:
    for i in range(length):
        password+=random.choice(characters)
print("Generated password : "+password)
print("Password strength : "+check_strength(password))
