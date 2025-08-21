import csv
import os

books=[]
member=[]

def add_book():
    new_book=input("Enter the book to be added")
    books.append(new_book)

def add_member():
    new_member=input("Enter the member to be added")
    member.append(new_member)

def borrow_book():
    bor_book=input("Enter the book to be borrowed")
    if bor_book not in books:
       raise ValueError("Book is not present in library")
    else:
        books.remove(bor_book)
        print(f"Book '{bor_book}' borrowed successfully")
    
def return_book():
    ret_book=input("Enter the book you want to return")
    if ret_book not in books:
        books.append(ret_book)
    else:
        print("Book already present")


def show_books():
    if books:
        print("Books available are : ",books)
    else:
        print("Books are not available")

def show_members():
    if member:
        print("Library members:", member)
    else:
        print("No members registered.")