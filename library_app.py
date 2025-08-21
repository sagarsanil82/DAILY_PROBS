########### Menu #########
from library_manager import add_book,add_member,borrow_book,return_book,show_books,show_members,load_book,save_details

print("Welcome to Library")


def display_menu():
    print("======Main Menu======")
    print("1. To add a Book")
    print("2. To add a Member")
    print("3. To borrow a book")
    print("4. To return a book")
    print("5. To show a book")
    print("6. To display members")
    print("7. Exit")


def menu():
    load_book()
    while True:
        display_menu()
        try:
            inpt=int(input("Enter your choice"))
        except:
            print("Enter a valid number")
            continue
        if inpt==1:
            print("Add a book to the collection")
            add_book()
        elif inpt==2:
            print("Add a member")
            add_member()
        elif inpt==3:
            print("Borrow a book")
            borrow_book()
        elif inpt==4:
            print("Return a book")
            return_book()
        elif inpt==5:
            print("To display a book")
            show_books()
        elif inpt==6:
            print("To display Members")
            show_members()
        elif inpt==7:
            print("Exit")
            break
        else:
            print("Invalid option")         

if __name__=="__main__":
    menu()