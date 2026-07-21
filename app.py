import database 

User_Choice = """
Enter:
- 'a' to add a new book
- 'l' to list all books 
- 'r' to mark a book as read 
- 'd' to delete a book 
- 'q' to quit
Your choice:"""

def menu():
    User_input = input(User_Choice)
    while User_Choice != 'q':
        if User_input =='a':
            prompt_add_Book()
        elif User_input =='l':
            list_books()
        elif User_input =="r":
            prompt_read_book()
        elif User_input =='d':
            prompt_delete_book()
        else:
            print("Invalid command ")
        User_input = input(User_Choice)

def prompt_add_Book():
    name = input("Enter the new book name ")
    author=input("Enter the new book author")

    database.add_books(name,author)

def list_books():
    books=database.get_all_books()
    for book in books:
        print(book)

def prompt_read_book():
    name = input('Enter the name of the book you just finished reading')

    database.mark_book_as_read(name)


def prompt_delete_book():
    name = input("Enter the name of the book you wish to delete")

    database.delete_book(name)


menu()



