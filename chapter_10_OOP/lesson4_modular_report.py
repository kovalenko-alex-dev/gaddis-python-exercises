# --- JUNIOR-РЕАЛИЗАЦИЯ (классические классы по Гэддису) ---
# В реальном проекте этот класс лежит в соседнем файле models.py
# и подключается строкой: from models import Expense
class Expense:
    def __init__(self, category, amount):
        self.category = category
        self.amount = amount

    def with_vat(self):
        return self.amount * 1.2


# Основной рабочий скрипт (main.py)
expenses = [
    Expense("Hosting", 100),
    Expense("Software", 250),
    Expense("Office", 50)
]

total_with_vat = 0
for item in expenses:
    cost = item.with_vat()
    print(f"Категория: {item.category} | С НДС: {cost}")
    total_with_vat += cost

print(f"Итого расходов с НДС: {total_with_vat}\n")


# --- SENIOR-ВАРИАНТ (как это делают в автоматизации) ---
# @dataclass автоматически генерирует __init__ и избавляет от ручного прописывания self.атрибут = атрибут.
from dataclasses import dataclass


@dataclass
class SeniorExpense:
    category: str
    amount: float

    def with_vat(self):
        return self.amount * 1.2


senior_item = SeniorExpense("Hosting", 100)
print(f"Senior-объект: {senior_item} | С НДС: {senior_item.with_vat()}")
