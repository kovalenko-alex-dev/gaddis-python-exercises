# --- JUNIOR-РЕАЛИЗАЦИЯ (классические классы по Гэддису) ---
class Sale:
    def __init__(self, manager, revenue):
        self.manager = manager
        self.revenue = revenue


# Формируем список объектов (аналог таблицы продаж)
sales_report = [
    Sale("Alex", 1200),
    Sale("Kate", 850),
    Sale("Alex", 1500),
    Sale("John", 400)
]

# Фильтруем сделки от 1000 и считаем общую выручку
total_big_deals = 0
for sale in sales_report:
    if sale.revenue >= 1000:
        print(f"Крупная сделка: {sale.manager} — {sale.revenue}")
        total_big_deals += sale.revenue

print(f"Итого по крупным сделкам: {total_big_deals}\n")


# --- SENIOR-ВАРИАНТ (как это делают в автоматизации таблиц) ---
# В реальной аналитике цикл for заменяют на pandas.DataFrame для мгновенной фильтрации и подсчёта сумм.
import pandas as pd

df = pd.DataFrame([
    {"manager": "Alex", "revenue": 1200},
    {"manager": "Kate", "revenue": 850},
    {"manager": "Alex", "revenue": 1500},
    {"manager": "John", "revenue": 400}
])

big_deals = df[df["revenue"] >= 1000]
print(big_deals)
print(f"Итого по крупным сделкам: {big_deals['revenue'].sum()}")
