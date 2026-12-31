import csv
from io import StringIO

# Демонстрация чтения реестра заявок через csv.DictReader в памяти
raw_tickets = (
    "ticket;status\n"
    "T-1;open\n"
    "T-2;closed\n"
)

# Преобразуем строки в словари по заголовкам колонок
reader = csv.DictReader(StringIO(raw_tickets), delimiter=";")
tickets = list(reader)

print(tickets[0]["status"])
