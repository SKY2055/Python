user_name = str(input("Enter your name: ")).capitalize()
earth_weight = float(input("Enter your weight (on earth): "))

moon_factor = 0.165
moon_weight = earth_weight * moon_factor

x = (f"Hello {user_name}, your weight on the Moon would be {moon_weight} kg.")
print(x)

