class Book:
    def __init__(self, title, author, year):
        assert isinstance(title, str) and title, "Название должно быть непустой строкой"
        assert isinstance(author, str) and author, "Автор должен быть непустой строкой"
        assert isinstance(year, int) and year > 0, "Год должен быть положительным числом"
        self.title = title
        self.author = author
        self.year = year
        self.is_taken = False  # выдана ли книга

    def __str__(self):
        return f"{self.title} — {self.author} ({self.year})"


class Reader:
    MAX_BOOKS = 3  # лимит книг на руках

    def __init__(self, name):
        assert isinstance(name, str) and name, "Имя должно быть непустой строкой"
        self.name = name
        self.books = []

    def take(self, book):
        assert isinstance(book, Book), "Нужно передать объект Book"
        assert not book.is_taken, "Эта книга уже выдана"
        assert len(self.books) < Reader.MAX_BOOKS, "Достигнут лимит книг"
        book.is_taken = True
        self.books.append(book)

    def give_back(self, book):
        assert isinstance(book, Book), "Нужно передать объект Book"
        assert book in self.books, "У читателя нет этой книги"
        book.is_taken = False
        self.books.remove(book)

    def __str__(self):
        titles = ", ".join(b.title for b in self.books) or "нет книг"
        return f"{self.name}: {titles}"


if __name__ == "__main__":
    b1 = Book("Война и мир", "Толстой", 1869)
    b2 = Book("Преступление и наказание", "Достоевский", 1866)

    r = Reader("Аня")
    r.take(b1)
    r.take(b2)
    print(b1)
    print(r)

    r.give_back(b1)
    print(r)
