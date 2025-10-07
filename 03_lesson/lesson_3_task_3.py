from mailing import Mailing
from address import Address

# Создаем адреса
from_address = Address(123456, "Москва", "Ленина", 1, 10)
to_address = Address(654321, "Санкт-Петербург", "Пушкина", 2, 20)

# Создаем почтовое отправление
mailing = Mailing(to_address, from_address, 500, "AB123456789RU")

# Распечатываем отправление
print(mailing)
