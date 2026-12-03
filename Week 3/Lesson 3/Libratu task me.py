class Book:
    total_books = 0

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.borrowed = False
        Book.total_books += 1

    def borrow(self):
        if self.borrowed:
            print(f"'{self.title}' is already borrowed.")
        else:
            self.borrowed = True
            print(f"You have borrowed '{self.title}'.")

    def return_book(self):
        if not self.borrowed:
            print(f"'{self.title}' is already available.")
        else:
            self.borrowed = False
            print(f"You have returned '{self.title}'.")

    def print_details(self):
        status = "Borrowed" if self.borrowed else "Available"
        print(f"Title: {self.title}, Author: {self.author}, Status: {status}")


def find_book_by_title(books, title_input):
    target = title_input.strip().lower()
    for book in books:
        if book.title.lower() == target:
            return book
    return None


books = [
    Book("Dune", "Frank Herbert"),
    Book("Matilda", "Roald Dahl"),
    Book("The Hobbit", "J. R. R. Tolkien"),
]

while True:
    print("\n--- Library Menu ---")
    print("1. List all books and total count")
    print("2. Borrow a book by title")
    print("3. Return a book by title")
    print("4. Exit")

    choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
        for book in books:
            book.print_details()
        print(f"Total books: {Book.total_books}")
    elif choice == "2":
        title_to_borrow = input("Enter book title to borrow: ")
        book = find_book_by_title(books, title_to_borrow)
        if book:
            book.borrow()
        else:
            print(f"No book found with title '{title_to_borrow.strip()}'.")
    elif choice == "3":
        title_to_return = input("Enter book title to return: ")
        book = find_book_by_title(books, title_to_return)
        if book:
            book.return_book()
        else:
            print(f"No book found with title '{title_to_return.strip()}'.")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")