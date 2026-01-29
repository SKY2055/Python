#Task Name: The "Smart Task Manager" CLI Application 
"""
Description: 

Create a Command Line Interface (CLI) application that manages a To-Do list. 
The application must save data to a JSON file so tasks persist after the program closes. 

Requirements: 

OOP: Create a Task class (attributes: title, status) and a TaskManager class. 
Data Structures: Use a List of Dictionaries to store tasks. 
File Handling & JSON: Load tasks from tasks.json on startup and save them when the program exits or a 
task is added. 
Error Handling: Use try-except to handle corrupted JSON files or invalid user inputs (e.g., entering a 
string when an integer is expected). 
Control Flow: A while loop for the main menu. 
Functions: Separate logic into functions (add, view, delete, mark complete). 
Virtualenv: (Conceptual) The code should be runnable in a clean environment.
"""
import json
import os
import sys

FILE = "tasks.json"


class Task:
    def __init__(self, title, status="Pending"):
        self.title = title
        self.status = status

    def to_dict(self):
        return {
            "title": self.title,
            "status": self.status
        }


class TaskManager:
    def __init__(self):
        self.tasks = []
        self.load_from_json()

    def load_from_json(self):
        if os.path.exists(FILE):
            try:
                with open(FILE, "r") as f:
                    self.tasks = json.load(f)
            except (json.JSONDecodeError, IOError):
                print("Corrupted JSON file.")
                self.tasks = []

    def save_to_json(self):
        with open(FILE, "w") as f:
            json.dump(self.tasks, f, indent=4)

    def add_task(self):
        title = input("Enter task title: ").strip()
        if not title:
            print("Title cannot be empty.")
            return

        task = Task(title)
        self.tasks.append(task.to_dict())
        self.save_to_json()
        print(f"Task '{title}' added.")

    def view_tasks(self):
        if not self.tasks:
            print("\nNo tasks available.")
            return

        print("\nTo-Do List:")
        for idx, task in enumerate(self.tasks, start=1):
            print(f"{idx}. {task['title']} - {task['status']}")

    def delete_task(self):
        title = input("Enter task title to delete: ").strip()

        for task in self.tasks:
            if task["title"].lower() == title.lower():
                self.tasks.remove(task)
                self.save_to_json()
                print(f"Task '{title}' deleted.")
                return

        print("Task not found.")

    def mark_complete(self):
        title = input("Enter task title to mark complete: ").strip()

        for task in self.tasks:
            if task["title"].lower() == title.lower():
                task["status"] = "Completed"
                self.save_to_json()
                print(f"Task '{title}' marked as completed.")
                return

        print("Task not found.")



manager = TaskManager()

menu = {
    "1": "Add Task",
    "2": "View Tasks",
    "3": "Delete Task",
    "4": "Mark Task as Completed",
    "5": "Exit"
}

while True:
    print("\n---------- MENU ----------")
    for key, value in menu.items():
        print(f"{key}. {value}")

    choice = input("Enter choice: ")

    try:
        if choice == "1":
            manager.add_task()

        elif choice == "2":
            manager.view_tasks()

        elif choice == "3":
            manager.delete_task()

        elif choice == "4":
            manager.mark_complete()

        elif choice == "5":
            print("\nProgram terminated.")
            sys.exit()

        else:
            print("Invalid choice.")

    except Exception as e:
        print(f"Error: {e}")

