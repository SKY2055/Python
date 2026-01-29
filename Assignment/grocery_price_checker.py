prices = {"Apple": 2, "Banana": 1, "Milk": 5}

cart = ["Apple", "Apple", "Milk", "Banana"]
set_cart = set(cart)
set_cart = list(set_cart)

total_cost = 0

for item in cart:
    if item in prices:
        print(f"Price of {item} is {prices[item]}.")
        total_cost += prices[item]
print("\nUnique items: ",set_cart)
print("Total bill: $",total_cost)
