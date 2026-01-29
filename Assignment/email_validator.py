email = input("Enter email: ")

if "@" in email and ".com" in email:
    print(f"Valid Email: {email}")
else:
    print("Invalid format.")

username = email.split("@")
print(username[0])