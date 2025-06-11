class Rectangle:
    def __init__(self, x1, y1, x2, y2):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def get_title(self):
        return self.title

    def get_author(self):
        return self.author


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, book):
        books_to_keep = []
        for current_book in self.books:
            if not (current_book.title == book.title and current_book.author == book.author):
                books_to_keep.append(current_book)
        self.books = books_to_keep

    def search_books(self, search_string):
        ret = []
        search = search_string.lower()
        for book in self.books:
            if search in book.title.lower() or search in book.author.lower():
                ret.append(book)
        return ret
