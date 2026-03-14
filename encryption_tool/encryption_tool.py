msg = input("Enter your message:")
shift = 3

encrypted = ""
for char in msg:
    encrypted += chr(ord(char) + shift)
print("Encrypted Message", encrypted)