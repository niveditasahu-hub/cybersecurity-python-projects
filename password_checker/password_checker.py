password = input("Enter a Password")

has_upper = False
has_digit = False
has_special = False

for char in password:
    if char.isupper():
        has_upper = True
    elif char.isdigit():
        has_digit = True
    elif not char.isalnum():
        has_special = True

if len(password) >= 8 and has_upper and has_digit and has_special:
    print("Strong Password")
elif len(password) >= 8:
    print("Medium Password")
else: 
    print("Weak Password")