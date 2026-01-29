secret = 1234

attempts = 1
max_attempts = 3

while attempts <= max_attempts:
    user = int(input("Enter PIN: "))
    
    if secret == user:
        print("Access Granted.")
        break
        
    else:
        print("Wrong PIN, try again.")
        
        if attempts == 2:
            print("You have 1 attempt left. System might lock.")
        
    attempts+=1

else:
    print("System locked.")