import unittest
from models.book import Book
from models.reader import Reader
from exceptions import ValidationError


class TestBook(unittest.TestCase):
    # Тест для проверки валидности создание книги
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


    # Тест для проверки отрицательного total_copies, при total_copies <0 выдается ошибка
    def test_negative_total_copies(self):
        # Подготовка: создаем не валидную книгу
        with self.assertRaises(ValidationError):
            Book(
                id = 1,
                title = 'Изучаем Python',
                author = 'Эрик Мэтиз',
                isbn = '1234567890123',
                year = 2017,
                total_copies = -5,
                available_copies = 1
            )


    # Тест для проверки что если available > total, кидается ошибка.
    def test_available_more_than_total(self):
        # Подготовка: создаем не валидную книгу
        with self.assertRaises(ValidationError):
            Book(
                id = 1,
                title = 'Изучаем Python',
                author = 'Эрик Мэтиз',
                isbn = '1234567890123',
                year = 2017,
                total_copies = 3,
                available_copies = 10
            )


    # Тест для проверки пустого title. При пустом значений выдается ошибка
    def test_empty_title(self):
        # Подготовка: создаем не валидную книгу
        with self.assertRaises(ValidationError):
            Book(
                id = 1,
                title = '',
                author = 'Эрик Мэтиз',
                isbn = '1234567890123',
                year = 2017,
                total_copies = 3,
                available_copies = 3
            )


    # Тест для проверки длины isbn. при длине != 13, выдается ошибка
    def test_invalid_isbn_length(self):
        # Подготовка: создаем не валидную книгу
        with self.assertRaises(ValidationError):
            Book(
                id = 1,
                title = 'Изучаем Python',
                author = 'Эрик Мэтиз',
                isbn = '12345',
                year = 2017,
                total_copies = 3,
                available_copies = 2
            )


class TestReader(unittest.TestCase):
    # Тест для проверки валидности создание книги
    def test_create_valid_reader(self):
        # Подготовка: создаём валидную книгу
        reader = Reader(
            id = 1,
            name = 'Тогаев Батыржан Уткирович',
            email = 'Batyrzhan@icloud.com',
            phone = '87784244057',
            registered_at = '2020-02-20',
            is_blocked = False
        )

        # Проверка: сохранения полей
        self.assertEqual(reader.id, 1)
        self.assertEqual(reader.name, 'Тогаев Батыржан Уткирович')
        self.assertEqual(reader.is_blocked, False)


    def test_empty_name(self):
        with self.assertRaises(ValidationError):
            reader = Reader(
                id = 1,
                name = '',
                email = 'Batyrzhan@icloud.com',
                phone = '87784244057',
                registered_at = '2020-02-20',
                is_blocked = False
            )


    def test_invalid_email(self):
        with self.assertRaises(ValidationError):
            reader = Reader(
                id = 1,
                name = 'Батыржан Тогаев',
                email = 'Batyrzhanicloud.com',
                phone = '87784244057',
                registered_at = '2020-02-20',
                is_blocked = False
            )


    def test_invalid_date_format(self):
        with self.assertRaises(ValidationError):
            reader = Reader(
                id = 1,
                name = 'Батыржан Тогаев',
                email = 'Batyrzhani@cloud.com',
                phone = '87784244057',
                registered_at = '2020,02,20',
                is_blocked = False
            )


    def test_default_is_blocked(self):
        reader = Reader(
            id = 1,
            name = 'Батыржан Тогаев',
            email = 'Batyrzhan@icloud.com',
            phone = '87784244057',
            registered_at = '2020-02-20'
        )
        self.assertFalse(reader.is_blocked)