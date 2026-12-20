from dataclasses import dataclass
from exceptions import ValidationError
from datetime import date

@dataclass
class Reader:
    id: int
    name: str
    email: str
    phone: str
    registered_at: str
    is_blocked: bool = False

    def __post_init__(self):
        if self.id <= 0:
            raise ValidationError('ID читателя должен больше 0')
        if not self.name:
            raise ValidationError('ФИО не должно быть пустым')
        if '@' not in self.email:
            raise ValidationError('Указан некорректный email')
        if not self.phone:
            raise ValidationError('Номер телефона не должен быть пустым')
        try:
            date.fromisoformat(self.registered_at)
        except ValueError:
            raise ValidationError('Укажите дату в формате YYYY-MM-DD')