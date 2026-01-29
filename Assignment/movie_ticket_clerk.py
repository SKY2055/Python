ticket_price = 100

age = int(input("Enter your age: "))

if age < 18:
    print("Access Denied. You are too young.")
    
elif age >= 18 and age < 65:
    print("Ticket costs $100")
    
elif age >=65:
    print("Ticket cost $80 (Discount applied).")