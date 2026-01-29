def apply_discount(original_price, discount_percent):
    saved_amount = original_price * (discount_percent / 100)
    final_price = original_price - saved_amount
    
    return final_price

shirt = apply_discount(50, 10)
laptop = apply_discount(1000, 20)

print("Final price of Shirt: ",shirt)
print("Final price of Laptop: ",laptop)