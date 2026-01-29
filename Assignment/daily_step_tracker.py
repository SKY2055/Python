from pprint import pprint

steps = []
days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

total_steps = 0
    
for day in days:
    step = int(input(f"Enter steps for {day}:"))
    steps.append(step) 

zipped_data = zip(days, steps)
final = list(zipped_data)

print("----Daily Step Tracker----")
for day,step in final:
    x = (f"{day} ----> {step} km steps")
    pprint(x)

total_steps = sum(steps)
count_steps = len(steps)
average = total_steps/count_steps

print(f"\nWeekly Total: {total_steps}") 
print(f"Average of Weekly Total: {average}") 