# from pprint import pprint

# gaming_convention_members = [
#     {"username": "Superman", "yob": 2000},
#     {"username": "Batman", "yob": 2001},
#     {"username": "Joker", "yob": 2002}
# ]

# gaming_convention_non_members = []

# user = input("Enter username: ").capitalize()
# dob = int(input("Enter year of birth: "))

# member_input = input("Are you a member? (True/False): ").strip().lower()

# if member_input == "true":
#     is_member = True
# elif member_input == "false":
#     is_member = False
# else:
#     print("Invalid member input")
#     exit()


# current_year = 2025
# age = current_year - dob

# exists_in_list = any(
#     i["username"] == user and i["yob"] == dob
#     for i in gaming_convention_members
# )

# if exists_in_list:
#     is_member = True
# else:
#     is_member = False

# entry_fee = 10.5 if is_member else 20.0

# if not exists_in_list:
#     gaming_convention_non_members.append({
#         "username": user,
#         "yob": dob
#     })
    
# x = (f" Members List: {gaming_convention_members}")
# y = (f"Non-Members List: {gaming_convention_non_members}")

# pprint(x)
# pprint(y)

# print("\n-- ID CARD --")
# print(f"Name : {user}")
# print(f"Age : {age}")
# print(f"Is Member : {is_member}")
# print(f"Entry Fee : {entry_fee}")

username = str(input("Enter username: ")).title()
birth_year = int(input("Enter birth's year: "))

is_member = str(input("True or False: ")).strip().lower()

current_year = 2026

current_age = current_year - birth_year

entry_fee = 0

if is_member == "true":
    entry_fee = 10.5
else:
    entry_fee = 20.0
    
print("\n--ID CARD--")
print("Username: ",username)
print("Age: ",current_age)
print("Is Member: ",is_member)
print("Entry fee: ", entry_fee)