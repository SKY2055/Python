import random
secret_number = random.randint(0,20)
attempt = 1
max_attempts = 5
while attempt <= max_attempts:
    number = int(input("Enter a number: "))

    if number == secret_number:
        print("Attempt", attempt, ": Lucky Winner")
        break
    elif number > secret_number:
        print("Attempt", attempt, ": You are above the lucky number.")
    else:
        print("Attempt", attempt, ": You are below the lucky number.")

    attempt += 1
else:
    print("Bad Luck")
    print("Secret Number:", secret_number)
