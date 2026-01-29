correct_number = 7

while True:
    user = input("Guess the number (or type 'quit'): ").strip().lower()

    if user == "quit":
        print("Print 'quit'.")
        break

    if not user.isdigit():
        print("Please enter a number.")
        continue

    if int(user) == correct_number:
        print("You won.")
        break
    else:
        print("Try again.")
