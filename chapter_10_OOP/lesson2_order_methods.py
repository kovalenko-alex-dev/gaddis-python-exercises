from dataclasses import dataclass

# ==========================================
# 1. Junior-реализация (классический класс Гэддиса)
# ==========================================
class Order:
    def __init__(self, item, price):
        self.item = item
        self.price = price

    # Метод увеличения цены на стоимость доставки
    def add_delivery(self, delivery_cost):
        self.price += delivery_cost

    # Метод применения скидки
    def apply_promo(self, discount):
        self.price -= discount

    # Красивый вывод объекта при вызове print()
    def __str__(self):
        return f"[Junior] Заказ: {self.item} | Итого: {self.price}"

order_1 = Order("Headphones", 100.0)
order_1.add_delivery(15.0)
order_1.apply_promo(20.0)
print(order_1)

# ==========================================
# 2. Senior-вариант (автоматизация через @dataclass)
# ==========================================
# @dataclass сам создаёт __init__ и красивый __str__, нам остаётся написать только методы действий
@dataclass
class SeniorOrder:
    item: str
    price: float

    def add_delivery(self, delivery_cost: float):
        self.price += delivery_cost

    def apply_promo(self, discount: float):
        self.price -= discount

order_2 = SeniorOrder("Mechanical Keyboard", 120.0)
order_2.add_delivery(10.0)
order_2.apply_promo(15.0)
print(f"[Senior] {order_2}")
