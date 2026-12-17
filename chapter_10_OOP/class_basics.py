class Product:
    """Карточка товара с двумя обычными открытыми атрибутами."""

    def __init__(self, name, price):
        # __init__ - конструктор: Python вызывает его при создании объекта.
        # self - ссылка на текущую создаваемую карточку.
        self.name = name    # атрибут объекта <- параметр функции
        self.price = price  # атрибут объекта <- параметр функции


# Создание объекта: вызываем класс как функцию, self подставляется сам.
item = Product("Laptop", 1200)

# Чтение атрибутов через точку.
print(item.name)   # Laptop
print(item.price)  # 1200

# Из одного класса можно создать сколько угодно объектов.
other = Product("Mouse", 25)
print(other.name)   # Mouse
print(other.price)  # 25
