"""Example solution for the Book List task."""

class Book:
    def __init__(self, title, author, publication_year):
        self.title = title
        self.author = author
        self.publication_year = publication_year

    def print_details(self):
        print(f"Title: {self.title}, Author: {self.author}, Year: {self.publication_year}")


books = [
    Book("Dune", "Frank Herbert", 1965),
    Book("Matilda", "Roald Dahl", 1988),
    Book("The Hobbit", "J. R. R. Tolkien", 1937),
]

for book in books:
    book.print_details()
