class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price
        self.is_available = True # Status awal buku tersedia

    def borrow_book(self):
        if self.is_available:
            self.is_available = False
            return f"Buku '{self.title}' berhasil dipinjam."
        return f"Maaf, buku '{self.title}' sedang tidak tersedia."

    def return_book(self):
        self.is_available = True
        return f"Buku '{self.title}' telah dikembalikan."