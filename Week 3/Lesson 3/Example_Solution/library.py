"""Example solution for the Library task."""


class Book:
    count = 0

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.borrowed = False
        Book.count += 1

    def borrow(self):
        if self.borrowed:
            print(f"{self.title} is already borrowed.")
        else:
            self.borrowed = True
            print(f"You borrowed {self.title}.")

    def return_book(self):
        if not self.borrowed:
            print(f"{self.title} is already available.")
        else:
            self.borrowed = False
            print(f"You returned {self.title}.")

    def print_details(self):
        if self.borrowed:
            status = "Borrowed"
        else:
            status = "Available"
        print(f"{self.title} by {self.author} - {status}")


books = [
    Book("Dune", "Frank Herbert"),
    Book("Matilda", "Roald Dahl"),
    Book("The Hobbit", "J. R. R. Tolkien"),
]

while True:
    print("\n1. List books\n2. Borrow a book\n3. Return a book\n4. Exit")
    choice = input("Choose an option: ").strip()

    if choice == "1":
        print(f"Total books: {Book.count}")
        for book in books:
            book.print_details()
    elif choice == "2" or choice == "3":
        title = input("Enter the book title: ").strip().lower()
        for book in books:
            if book.title.lower() == title:
                if choice == "2":
                    book.borrow()
                else:
                    book.return_book()
                break
        else:
            print("Book not found.")
    elif choice == "4":
        break
    else:
        print("Please choose an option from 1 to 4.")
