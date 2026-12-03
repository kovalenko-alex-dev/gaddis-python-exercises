# Сырые данные прайс-листа (имитация ответа от парсера)
prices = {
    'bread': 50,
    'milk': 80,
    'cheese': 300
}

# База скидок (есть не на все товары)
discounts = {
    'cheese': 50
}

# 1. МЕТОД .get(): безопасное чтение без падения программы (защита от KeyError)
# Если товара нет в словаре скидок, .get() вернёт 0 вместо ошибки
milk_discount = discounts.get('milk', 0)
cheese_discount = discounts.get('cheese', 0)
print(f'Скидка на молоко: {milk_discount} руб., на сыр: {cheese_discount} руб.\n')

# 2. МЕТОД .items(): распаковка ключа и значения за один проход цикла
print('--- Товары дороже 60 руб. ---')
for product, price in prices.items():
    if price > 60:
        print(f'{product}: {price} руб.')

# 3. МЕТОД .values(): работа напрямую со значениями (экономим память без list())
total = 0
for price in prices.values():
    total += price

# Фишка Senior-уровня: ту же сумму можно посчитать встроенной функцией в одну строку
fast_total = sum(prices.values())

# Проверка наличия конкретного значения в словаре
has_cheap_item = 50 in prices.values()

print(f'\nИтоговая сумма (через цикл): {total} руб.')
print(f'Итоговая сумма (через sum): {fast_total} руб.')
print(f'Есть ли товар ровно за 50 руб.: {has_cheap_item}')
