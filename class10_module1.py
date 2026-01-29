
import math

print(math.pi)      
print(math.sqrt(16))

from random import randint, choice


print(randint(1, 10))  
options = ['apple', 'banana', 'cherry']
print(choice(options))

#import module_name as alias


import datetime as dt

now = dt.datetime.now()
print(f"Current date and time: {now}")
print(f"Current year: {now.year}")

PI = 3.14159

def greet(name):
    """Returns a simple greeting."""
    return f"Hello, {name}! Welcome."

def add_numbers(x, y):
    """Adds two numbers."""
    return x + y

def calculate_area(radius):
    """Calculates area of a circle."""
    return PI * radius * radius

if __name__ == "__main__":
    print(f"Testing add_numbers(5, 3): {add_numbers(5, 3)}")
    print(f"Testing greet('Alice'): {greet('Alice')}")
    print(f"Area of Circle: {calculate_area(4)}")

