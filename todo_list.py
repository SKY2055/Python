#Project 3: Personal To-Do List App
#(CLI) (todo_list.py)
#Description: Command-line task management system.
#python
"""
To-Do List Manager

Features:
1. Add, delete, update tasks
2. Mark tasks as complete
3. Set priorities (High, Medium, Low)
4. Add due dates
5. Filter tasks by status/priority
6. Persistent storage using JSON

Tasks:
Basic CRUD operations
Add priority levels
Implement date handling
Add task categories/tags
Create search functionality

Add statistics (tasks
completed/day)
"""
from pprint import pprint
import sys
import json
import os

todo_list = "todo_list.json"
to_do_list = []

def load_from_json():
    global to_do_list
    if os.path.exists(todo_list):
        with open(todo_list, "r") as file:
            try:
                to_do_list = json.load(file)
            except json.JSONDecodeError:
                to_do_list = []
    else:
        to_do_list = []

def save_to_json():
    with open(todo_list, "w") as file:
        json.dump(to_do_list, file, indent=4)

def create_task(date, task, priority, status):
    task_dict = {
        "Date": date,
        "Task": task,
        "Priority": priority,
        "Status": status
    }

    to_do_list.append(task_dict)
    save_to_json()

    print("\nTask added.")
    pprint(task_dict)

def delete_task(task_name):
    for task in to_do_list:
        if task["Task"].lower() == task_name.lower():
            to_do_list.remove(task)
            save_to_json()
            print(f"\nTask '{task_name}' deleted.")
            return
    print("\nTask not found.")

def update_task(task_name):
    for task in to_do_list:
        if task["Task"].lower() == task_name.lower():
            print("\nCurrent Task:")
            pprint(task)

            new_date = input("New Date (leave blank to keep same): ")
            new_task = input("New Task Name (leave blank to keep same): ")
            new_priority = input("New Priority (High/Medium/Low): ")
            new_status = input("New Status (Pending/Completed): ")

            if new_date:
                task["Date"] = new_date
            if new_task:
                task["Task"] = new_task
            if new_priority:
                task["Priority"] = new_priority.capitalize()
            if new_status:
                task["Status"] = new_status.capitalize()

            save_to_json()
            print("\nTask updated successfully!")
            pprint(task)
            return

    print("\nTask not found.")

def filter_by_status(status):
    found = False
    print("\nTasks with status:", status)
    for task in to_do_list:
        if task["Status"].lower() == status.lower():
            pprint(task)
            found = True
    if not found:
        print("No tasks found.")

def filter_by_priority(priority):
    found = False
    print("\nTasks with priority:", priority)
    for task in to_do_list:
        if task["Priority"].lower() == priority.lower():
            pprint(task)
            found = True
    if not found:
        print("No tasks found.")

def view_tasks():
    if not to_do_list:
        print("\nNo tasks available.")
    else:
        print("\nTo-Do List:")
        pprint(to_do_list)

def main():
    load_from_json()

    menu = {
        "1": "Add Task",
        "2": "Delete Task",
        "3": "Update Task",
        "4": "Filter by Status",
        "5": "Filter by Priority",
        "6": "View All Tasks",
        "7": "Exit"
    }

    while True:
        print("\n---------- MENU ----------")
        for k, v in menu.items():
            print(f"{k}. {v}")

        choice = input("Enter choice: ")

        if choice == "1":
            date = input("Enter Date (YYYY-MM-DD): ")
            task = input("Enter Task: ")
            priority = input("Priority (High/Medium/Low): ").capitalize()
            status = input("Status (Pending/Completed): ").capitalize()
            create_task(date, task, priority, status)

        elif choice == "2":
            task = input("Enter Task Name to Delete: ")
            delete_task(task)

        elif choice == "3":
            task = input("Enter Task Name to Update: ")
            update_task(task)

        elif choice == "4":
            status = input("Enter Status (Pending/Completed): ")
            filter_by_status(status)

        elif choice == "5":
            priority = input("Enter Priority (High/Medium/Low): ")
            filter_by_priority(priority)

        elif choice == "6":
            view_tasks()

        elif choice == "7":
            print("\nProgram terminated.\n")
            sys.exit()

        else:
            print("\nInvalid choice.")

if __name__ == "__main__":
    main()


