import unittest
from models.book import Book
from exceptions import ValidationError


class TestBook(unittest.TestCase):
    # Тест для проверки валиднодности создание книги
    def test_create_valid_book(self):
        # Подготовка: создаём валидную книгу
        book = Book(
            id = 1,
            title = 'Изучаем Python',
            author = 'Эрик Мэтиз',
            isbn = '1234567890123',
            year = 2017,
            total_copies = 5,
            available_copies = 5
        )

        # Проверка: сохранения полей
        self.assertEqual(book.id, 1)
        self.assertEqual(book.title, 'Изучаем Python')
        self.assertEqual(book.total_copies, 5)
        self.assertEqual(book.available_copies, 5)