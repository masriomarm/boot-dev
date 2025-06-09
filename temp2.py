class Book:
    """
    Represents a book with a title and an author.
    """

    def __init__(self, title, author):
        """
        Initializes a Book instance.

        Args:
          title: The title of the book.
          author: The author of the book.
        """
        self.title = title
        self.author = author

    def __repr__(self):
        """
        Provides a developer-friendly string representation of the Book object.
        """
        return f"Book(title='{self.title}', author='{self.author}')"


class Library:
    """
    Represents a library that can hold and manage a collection of books.
    """

    def __init__(self, name):
        """
        Initializes a Library instance.

        Args:
          name: The name of the library.
        """
        self.name = name
        self.books = []

    def add_book(self, book):
        """
        Adds a Book instance to the library's collection.

        Args:
          book: An instance of the Book class.
        """
        self.books.append(book)

    def remove_book(self, book):
        """
        Removes a book from the library's collection based on its title and author.

        Args:
          book: The Book instance to remove.
        """
        books_to_keep = []
        for current_book in self.books:
            if not (current_book.title == book.title and current_book.author == book.author):
                books_to_keep.append(current_book)
        self.books = books_to_keep

    def search_books(self, search_string):
        """
        Searches for books in the library where the search string appears in the
        title or author (case-insensitive).

        Args:
          search_string: The string to search for.

        Returns:
          A list of Book objects that match the search criteria, in the order
          they were added.
        """
        found_books = []
        search_lower = search_string.lower()
        for book in self.books:
            if search_lower in book.title.lower() or search_lower in book.author.lower():
                found_books.append(book)
        return found_books


# Example Usage:
if __name__ == '__main__':
    # Create a library
    my_library = Library("City Central Library")

    # Create some book instances
    book1 = Book("The Hitchhiker's Guide to the Galaxy", "Douglas Adams")
    book2 = Book("Pride and Prejudice", "Jane Austen")
    book3 = Book("To Kill a Mockingbird", "Harper Lee")
    book4 = Book("The Lord of the Rings", "J.R.R. Tolkien")
    book5 = Book("Jane Eyre", "Charlotte Brontë")

    # Add books to the library
    my_library.add_book(book1)
    my_library.add_book(book2)
    my_library.add_book(book3)
    my_library.add_book(book4)
    my_library.add_book(book5)

    print(f"Books in {my_library.name}:")
    for book in my_library.books:
        print(f"- {book.title} by {book.author}")
    # Expected output:
    # - The Hitchhiker's Guide to the Galaxy by Douglas Adams
    # - Pride and Prejudice by Jane Austen
    # - To Kill a Mockingbird by Harper Lee
    # - The Lord of the Rings by J.R.R. Tolkien
    # - Jane Eyre by Charlotte Brontë

    print("\nSearching for 'jane':")
    found = my_library.search_books("jane")
    for book in found:
        print(f"- Found: {book.title} by {book.author}")
    # Expected output:
    # - Found: Pride and Prejudice by Jane Austen
    # - Found: Jane Eyre by Charlotte Brontë

    print("\nSearching for 'the':")
    found_the = my_library.search_books("the")
    for book in found_the:
        print(f"- Found: {book.title} by {book.author}")
    # Expected output:
    # - Found: The Hitchhiker's Guide to the Galaxy by Douglas Adams
    # - Found: The Lord of the Rings by J.R.R. Tolkien

    print(f"\nRemoving '{book2.title}'...")
    my_library.remove_book(book2)

    print(f"\nCurrent books in {my_library.name}:")
    for book in my_library.books:
        print(f"- {book.title} by {book.author}")
    # Expected output:
    # - The Hitchhiker's Guide to the Galaxy by Douglas Adams
    # - To Kill a Mockingbird by Harper Lee
    # - The Lord of the Rings by J.R.R. Tolkien
    # - Jane Eyre by Charlotte Brontë
