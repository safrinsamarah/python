class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.is_available = True

    def display_info(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Year:", self.year)
        print("Available:", self.is_available)

    def lend(self):
        self.is_available = False


# Create 3 book objects
book1 = Book("Harry Potter", "J.K. Rowling", 1997)
book2 = Book("The Alchemist", "Paulo Coelho", 1988)
book3 = Book("The Hobbit", "J.R.R. Tolkien", 1937)

# Store books in a list
books = [book1, book2, book3]

# Display all books
print("BOOK LIST")
for book in books:
    book.display_info()

# Lend one book
book2.lend()

# Display updated book list
print("AFTER LENDING A BOOK")
for book in books:
    book.display_info()