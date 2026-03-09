import unittest
from clsbuku import Book

class TestBook(unittest.TestCase):
    def setUp(self):
        # Objek awal yang akan dites berulang kali
        self.buku_saya = Book("Catatan Juang", "Fiersa Besari", 85000)

    def test_initial_state(self):
        # Memastikan buku pertama kali tersedia
        self.assertTrue(self.buku_saya.is_available)
        self.assertEqual(self.buku_saya.title, "Catatan Juang")

    def test_borrow_book(self):
        # Menguji fitur pinjam buku
        hasil = self.buku_saya.borrow_book()
        self.assertFalse(self.buku_saya.is_available) # Setelah dipinjam, status jadi False
        self.assertIn("berhasil dipinjam", hasil)

if __name__ == '__main__':
    unittest.main()