class Book:
    def __init__(self, title, author, publication_year):
        self.title = title
        self.author = author
        self.publication_year = publication_year

    def print_details(self):
        print(f"Title: {self.title}, Author: {self.author}, Year: {self.publication_year}")


book1 = Book("Dune", "Frank Herbert", 1965)
book2 = Book("Matilda", "Roald Dahl", 1988)
book3 = Book("The Hobbit", "J. R. R. Tolkien", 1937)

books = [book1, book2, book3]

for book in books:
    book.print_details()