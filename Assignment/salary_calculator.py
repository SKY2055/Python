def calculate_salary(hours,hourly_rate):
    gross = hours * hourly_rate
    
    if gross > 5000:
        tax = (10/100) * gross
    else:
        tax = (5/100) * gross
        
    final_net_salary = gross -tax 
    return final_net_salary

print(f"\nJohn worked 40 hrs @100, final net salary is {calculate_salary(40,100)}.")
print(f"Jane worked 60 hrs @200,  final net salary is {calculate_salary(60,200)}.\n")