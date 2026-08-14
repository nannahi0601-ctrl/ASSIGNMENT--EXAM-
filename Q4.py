

# Question 4

class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"{self.title} by {self.author} ({self.year})"

    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented
        return self.title == other.title and self.author == other.author

    def __hash__(self):
        # kept consistent with __eq__ so Books can still be used in sets/dicts
        return hash((self.title, self.author))

    def age(self, current_year):
        return current_year - self.year


class EBook(Book):
    def __init__(self, title, author, year, size_mb):
        super().__init__(title, author, year)
        self.size_mb = size_mb

    def __str__(self):
        return f"{super().__str__()} [eBook, {self.size_mb}MB]"

    def download_seconds(self, mbit_per_s):
        # size_mb is in megabytes, mbit_per_s is megabits per second
        size_mbit = self.size_mb * 8
        return round(size_mbit / mbit_per_s, 1)


class Library:
    def __init__(self):
        self.books = []

    def add(self, book):
        if book in self.books:
            print(f"'{book.title}' by {book.author} is already in the library - skipped.")
            return
        self.books.append(book)

    def find_by_author(self, author) -> list:
        return [b for b in self.books if b.author == author]

    def oldest(self) -> Book:
        return min(self.books, key=lambda b: b.year)

    def __len__(self):
        return len(self.books)



    # Demo


if __name__ == "__main__":
    b1 = Book("1984", "George Orwell", 1949)
    b2 = Book("Brave New World", "Aldous Huxley", 1932)
    b3 = Book("Fahrenheit 451", "Ray Bradbury", 1953)

    e1 = EBook("Dune", "Frank Herbert", 1965, size_mb=4.2)
    e2 = EBook("Neuromancer", "William Gibson", 1984, size_mb=2.5)

    print(b1)
    print(e1)

    print("b1 age in 2026:", b1.age(2026))
    print("e2 download time at 50 Mbit/s:", e2.download_seconds(50), "s")

    library = Library()
    for book in (b1, b2, b3, e1, e2):
        library.add(book)

    # duplicate add - same title/author, should be ignored
    duplicate = Book("1984", "George Orwell", 1949)
    library.add(duplicate)

    print("Library size:", len(library))
    print("Books by George Orwell:", [str(b) for b in library.find_by_author("George Orwell")])
    print("Oldest book:", library.oldest())
