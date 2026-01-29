# import json
# json_example_string = """
# {
# "name": "John Doe",
# "age": 30,
# "isStudent": false,
# "courses": [
#     {
#     "title": "History",
#     "credits": 3
#     },
#     {
#     "title": "Math",
#     "credits": 4
#     }
# ],
# "address": null
# }
# """

# data = json.loads(json_example_string)

# print(data)

# import json

# json_data_string = '{"ticker": "Himalaya", "price": 170.12, "isOpen": true}'

# python_data = json.loads(json_data_string)


# print(json_data_string)
# print(f"Type: {type(json_data_string)}")

# print(python_data)
# print(f"Type: {type(python_data)}")

# print(f"\nThe stock ticker is: {python_data['ticker']}")

# import json

# complex_json_string = """
# {
# "companyName": "Tech Solutions Inc.",
# "products": [
#     {
#     "id": "P001",
#     "name": "SuperWidget",
#     "specs": {
#         "storage": "256GB",
#         "ram": "8GB"
#     }
#     },
#     {
#     "id": "P002",
#     "name": "MegaDevice",
#     "specs": {
#         "storage": "512GB",
#         "ram": "16GB"
#     }
#     }
# ]
# }
# """
# data = json.loads(complex_json_string)
# print(data)

# company_products = data["products"]

# products_specs1 = company_products[0]
# specs_storage = products_specs1["specs"]
# parameter_to_print1 = specs_storage["storage"]

# products_specs2 = company_products[1]
# specs_ram = products_specs1["specs"]
# parameter_to_print2 = specs_ram["ram"]

# print("Storage: ",parameter_to_print1)
# print("RAM: ",parameter_to_print2)

# Activity 1: Convert User Data to JSON
# ** Create a Python dictionary that represents your own user profile. 
# It should include your name, an email, a list of hobbies, and a nested 
# object for your address (city, zip code). Then, serialize it into a nicely 
# formatted JSON string and print it.

# import json

# my_dict = {
#     "name": "Suraj Kumar Yadav",
#     "email": "surajtheyadav76@gmail.com",
#     "hobbies": ["Reading Novels","Trekking","Travelling to heritage sites"],
#     "address": {
#         "city": "Janakpur",
#         "zipcode": "45600"
#         }
    
# }

# data = json.dumps(my_dict, indent=4)
# print(data)