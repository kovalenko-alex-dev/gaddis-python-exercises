from dataclasses import dataclass

# ==========================================
# 1. Junior-реализация (классический класс Гэддиса)
# ==========================================
class OrderRow:
    def __init__(self, sku, price, qty):
        self.sku = sku
        self.price = price
        self.qty = qty
        # Вычисляемый атрибут (аналог формулы в соседнем столбце Excel)
        self.total = price * qty

# Создаём объект-строку и обновляем количество
row1 = OrderRow("KB-204", 45.0, 2)
row1.qty = 3
row1.total = row1.price * row1.qty  # Пересчитываем итог вручную

print(f"[Junior] Товар: {row1.sku} | Кол-во: {row1.qty} | Итого: {row1.total}")


# ==========================================
# 2. Senior-вариант (автоматизация через @dataclass)
# ==========================================
# Декоратор @dataclass сам генерирует __init__ и избавляет от повторения self.x = x
@dataclass
class SeniorOrderRow:
    sku: str
    price: float
    qty: int
    total: float = 0.0

    # Метод __post_init__ срабатывает сразу после автоматического __init__
    def __post_init__(self):
        self.total = self.price * self.qty

row2 = SeniorOrderRow("MS-101", 25.0, 4)
print(f"[Senior] Товар: {row2.sku} | Кол-во: {row2.qty} | Итого: {row2.total}")
