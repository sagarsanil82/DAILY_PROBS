import csv
import os
import json

library={"books":[],"member":[]}


def load_book():
    global library
    if os.path.exists("Library.json"):
        print("File exists")
        with open("Library.json",'r') as file:
            library=json.load(file)
    else:
        save_details()

def save_details():
    with open ("Library.json",'w') as file:
        json.dump(library, file,indent=4)
    print("✅ Details saved to Library.json") 

def add_book():
    new_book=input("Enter the book to be added")
    library["books"].append(new_book)
    save_details()

def add_member():
    new_member=input("Enter the member to be added")
    library["member"].append(new_member)
    save_details()

def borrow_book():
    bor_book=input("Enter the book to be borrowed")
    if bor_book not in library["books"]:
       raise ValueError("Book is not present in library")
    else:
        library["books"].remove(bor_book)
        print(f"Book '{bor_book}' borrowed successfully")
    save_details()

def return_book():
    ret_book=input("Enter the book you want to return")
    if ret_book not in library["books"]:
        library["books"].append(ret_book)
    else:
        print("Book already present")
    save_details()

def show_books():
    if library["books"]:
        print("Books available are : ",library["books"])
    else:
        print("Books are not available")

def show_members():
    if library["member"]:
        print("Library members:", library["member"])
    else:
        print("No members registered.")



# if __name__=="__main__":
#     load_book()

#     save_details()
