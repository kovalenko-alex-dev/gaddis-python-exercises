# 1. МЕТОД .update(): слияние данных из двух источников (каталог + карточка товара)
product_card = {'title': 'RTX 4070', 'price': 60000}
extra_details = {'price': 58500, 'memory': '12GB'}  # цена обновится, память добавится

product_card.update(extra_details)
print(f'1. Обновлённая карточка: {product_card}')

# 2. МЕТОД .setdefault(): группировка товаров по категориям без громоздких if/else
raw_items = [
    ('GPU', 'RTX 4070'),
    ('CPU', 'Ryzen 5 7500F'),
    ('GPU', 'RX 7600')
]
catalog = {}

for category, model in raw_items:
    # Если категории ещё нет — создаст пустой список [], затем сразу добавит модель
    catalog.setdefault(category, []).append(model)

print(f'2. Сгруппированный каталог: {catalog}')

# 3. МЕТОД .popitem(): выдернуть и удалить последнюю добавленную пару (ключ, значение)
last_category, models_list = catalog.popitem()
print(f'3. Извлечена последняя категория: {last_category} -> {models_list}')

# 4. МЕТОД .clear(): полная очистка словаря на месте (всегда возвращает None, вызываем без =)
product_card.clear()
print(f'4. Карточка после очистки буфера: {product_card}')
