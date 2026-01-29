#Create a Python program to manage a personal movie collection in JSON.
#Student Tasks / Commands
'''
Create folder movie_crud.
Create movies.json as storage.

Implement CRUD operations:
🔹 CREATE
Add a new movie:
----movie_id (unique)
----title
----director
----year
----genre

🔹 READ
View all movies
Search by title or director

🔹 UPDATE
Update movie info (year, genre) by movie_id

🔹 DELETE
Remove movie by movie_id
'''
from pprint import pprint
import sys
import json 
import os

movies = "movies.json"
list_movies = []

def load_from_json():
    if os.path.exists(movies):
        try:
            with open(movies, "r") as file:
                return json.load(file)
        except Exception as e:
            
            return []
    else:
        try:
            with open(movies, "x") as file:
                return []
        except Exception as e:
            print("Error: ",e)
            return []
        
        

        
def save_to_json(movie):
    with open(movies, "w") as file:
        json.dump(movie, file, indent=4)

def  create_movie(movie_id, title, director, year, genre):
    list_movie = load_from_json()
    print(type(list_movie))
    if any(m["Id"] == movie_id for m in list_movie):
        print("\nMovie ID already exists.")
        return
    
    dict_movies = {
        "Id" : movie_id,
        "Title" : title,
        "Director" : director,
        "Year" : year,
        "Genre" : genre
    }
    list_movie.append(dict_movies)
    print(list_movie)
    save_to_json(list_movie)
    print(f"\n{movie_id} added.")
    
def read_movie():
    global list_movies
    list_movie = load_from_json()
    list_movies = list_movie
    if not list_movie:
        print("\nNo movies available.")
        return
    
    print("\n----MOVIES LIST----")
    print(list_movie)
    
    search_movie = str(input("Search movies by title/director: ").lower())
    
    found = False
    
    for i in list_movie:
        if (search_movie.lower() in i["Title"].lower() or search_movie.lower() in i["Director"].lower()):
            print(i)
            found = True
            
    if not found:
        print("No matching result found.")
    
def update_movie(movie_id):
    
    list_movie = load_from_json()
    list_movies = list_movie
    if not list_movie:
        print("\nMovie not found.")
        return
        
    for i in list_movie:
        
        for x,y in i.items():
            
            if i[x] == movie_id:
                print(x, y)
                
                print(f"\nMovie found: {i['Title']}")
                
                new_year = input("Enter new year (press Enter to skip): ")
                new_genre = input("Enter new genre (press Enter to skip): ")
                
                if new_year:
                    if new_year.isdigit():
                        new_year = new_year
                    else:
                        new_year = input("Enter new year (must be number): ")
                    
                if new_year:
                    i["Year"] = new_year
                
                if new_genre:
                    i["Genre"] = new_genre
                
                save_to_json(list_movie)  
                print(f"\n{i['Id']} updated.")
                return
        
    print("\nMovie not found.")  
    
def  delete_movie(movie_id):
    global list_movies
    list_movie = load_from_json()
    for i in list_movie:
        if i["Id"] == movie_id:
            print(f"\n{i['Id']} found.")
            list_movie.remove(i)
            
            save_to_json(list_movie)
            print(f"\n{i['Id']} deleted.")
            return
    print("\nMovie not found.")


menu = {
        "1": "1. Add",
        "2": "2. View",
        "3": "3. Update",
        "4": "4. Delete",
        "5": "5. Exit"
    }


    
while True:
    
    print("\n---------- MENU ----------")
    for i in menu.values():
        print(i)

    choice = input("Enter choice: ")

    if choice == "1":
        movie_id = input("Add Movie's ID: ")
            
        if not movie_id.isdigit():
            print("\nEnter digits only.")
            continue  
        
        movie_id = int(movie_id)
        
        title = input("Add Title: ").capitalize()
        director = input("Add Director's name: ").title()
        
        year = input("Add year: ")
        
        if not year.isdigit():
            print("\nEnter digits only.")
            continue  
        
        year = int(year)
        
        genre = str(input("Add genre: ")).capitalize()
            
        create_movie(movie_id,title, director,year, genre)

    elif choice == "2":
        read_movie()

    elif choice == "3":
        movie_id = input("Enter Movie's ID: ")
        
        if not movie_id.isdigit():
            print("\nEnter digits only.")
            continue

        update_movie(int(movie_id))
        

    elif choice == "4":
        movie_id = input("Enter movie's ID: ")
        
        if not movie_id.isdigit():
            print("\nEnter digits only.")
            continue
        
        delete_movie(int(movie_id))
        
    elif choice == "5":
        print("\nProgram terminated.\n")
        sys.exit()

    else:
        print("\nInvalid choice.")