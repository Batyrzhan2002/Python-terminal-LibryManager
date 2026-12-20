from dataclasses import dataclass
from exceptions import ValidationError


@dataclass
class Book:
    id: int
    title: str
    author: str
    isbn: str
    year: int
    total_copies: int
    available_copies: int

    def __post_init__(self):
        if self.id <= 0:
            raise ValidationError('ID книги должен больше 0')
        if not self.title:
            raise ValidationError('Название не должно быть пустым')
        if not self.author:
            raise ValidationError('Автор не должен быть пустым')
        if len(self.isbn) != 13:
            raise ValidationError('Некорректный isbn')
        if self.year <= 0:
            raise ValidationError('Некорректный год')
        if self.total_copies < 0:
           raise ValidationError('Количество книг не может быть ниже 0')
        if self.available_copies < 0:
            raise ValidationError('Количество доступных книг не может быть отрицательным')
        if self.available_copies > self.total_copies:
            raise ValidationError('Доступных книг не должно быть больше общего количества')