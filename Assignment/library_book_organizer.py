returned_books = ["1984", "Hobbit", "1984", "Dune", "Hobbit"]

library = {
    '1984': 5,
    'Hobbit': 2
}

set_returned_book = set(returned_books)
list_returned_book = list(set_returned_book)


count = 0

for book in list_returned_book:
    
    if book in  library.keys():
        library[book] +=1
        
    
    else:
        library[book] = 1 
        

print(library)    
