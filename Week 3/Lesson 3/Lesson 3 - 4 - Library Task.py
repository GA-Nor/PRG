"""
LIBRARY

Create a simple library program where users can borrow and return books.

PART 1: BOOK CLASS
Create a Book class with:
- title and author instance attributes.
- a borrowed attribute, initially False.
- a class variable that counts how many books have been created.
- borrow() and return_book() methods that update the borrowed status.
- a print_details() method that prints the title, author and availability.

If a book is already borrowed, borrow() should print a message instead of
borrowing it again. return_book() should do the same for an available book.

PART 2: LIBRARY PROGRAM
1. Create at least three books with different titles and store them in a list.
2. Display a menu that lets the user:
   - list all books and show the total number of books
   - borrow a book by title
   - return a book by title
   - exit
3. Keep showing the menu until the user chooses to exit.
4. When borrowing or returning, find the book in the list and call the
   appropriate method. If the title is not found, print a message.

HINTS:
- Increment the class variable in the constructor.
- Use a for loop to search the list, and compare titles without regard to case.
- Use the borrowed attribute to decide whether a book is available.
"""
