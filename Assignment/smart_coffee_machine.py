coffee_price = 250

credit_amount = int(input("Enter credit :"))
sugar_level = input("Enter Sugar Preferences (HIGH/LOW): ").strip().lower()

for i in credit_amount:
    if credit_amount < coffee_price:
        print("\nInsufficient funds.")
        break
    
    elif credit_amount >= coffee_price and sugar_level == "high":
        print("\nDispensing Sweet Coffee.")
        x = credit_amount - coffee_price
        print(f"Change: {x}")
        break
        
    else:
        print("\nDispensing Black Coffee.")
        x = credit_amount - coffee_price
        print(f"Change: {x}")
        break