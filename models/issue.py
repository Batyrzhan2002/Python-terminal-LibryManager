from dataclasses import dataclass
from typing import Optional
from exceptions import ValidationError
from datetime import date, timedelta


@dataclass
class Issue:
    id: int
    book_id: int
    reader_id: int
    issued_at: str
    due_at: str
    returned_at: Optional[str] = None
    status: str = 'active'

    def __post_init__(self):
        if self.id <= 0:
            raise ValidationError('ID выдачи должен быть больше 0')
        if self.book_id <= 0:
            raise ValidationError('ID книги должен быть больше 0')
        if self.reader_id <= 0:
            raise ValidationError('ID читателя должен быть больше 0')

        try:
            issued_at = date.fromisoformat(self.issued_at)
        except ValueError:
            raise ValidationError('Укажите дату в формате YYYY-MM-DD')

        try:
            due_at = date.fromisoformat(self.due_at)
        except ValueError:
            raise ValidationError('Укажите дату в формате YYYY-MM-DD')
        if due_at != issued_at + timedelta(days=14):
            raise ValidationError('Срок возврата должен быть через 14 дней после выдачи')

        if self.status not in {'active', 'returned', 'overdue'}:
            raise ValidationError('Указан некорректный статус')

        if self.returned_at is not None:
            try:
                date.fromisoformat(self.returned_at)
            except ValueError:
                raise ValidationError('Укажите дату в формате YYYY-MM-DD')