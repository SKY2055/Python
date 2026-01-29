# File: main_program.py
import class10_module1

print("Running main_program.py")

message = class10_module1.greet("BIT Student")
print(message)

sum_result = class10_module1.add_numbers(10, 25)
print(f"The sum is: {sum_result}")

print(f"Value of PI from my_utils: {class10_module1.PI}")