#2. Password Strength Checker

import string

password = input("Enter Password ($Abcd@123!) ").strip()

def check_password_strength(password):
    
    password_length = len(password) 
    lowercase_check = any(c.islower() for c in password) #generator expression, checks for lowercase in characters of input(password)
    uppercase_check = any(c.isupper() for c in password)
    digit_check = any(c.isdigit() for c in password)
    special_character_check = any(c in string.punctuation for c in password)
    
    print("Lowercase: ",lowercase_check)
    print("Uppercase:",uppercase_check)
    print("Digit:",digit_check)
    print("Special Character: ",special_character_check)
    
    if password_length <= 8:
        print("Password is less than 8 characters.")
        
    else:
        pass
    

    if (lowercase_check and uppercase_check and digit_check and special_character_check):
        return("\nStrong Password")
    if ((uppercase_check or digit_check) and special_character_check):
        return("\nMedium Password")
    else:
        return("\nWeak Password")
    
print(f"{password} is {check_password_strength(password)}")
    