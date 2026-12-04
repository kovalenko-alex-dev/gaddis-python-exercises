# Имитация данных заказа из Telegram-бота
order = {
    'user_id': 849201,
    'pizza': 2,
    'cola': 1,
    'session_token': 'temp_xyz_99'
}

# 1. МЕТОД .pop(): забираем значение в переменную и сразу удаляем ключ из словаря
# Если ключ точно есть, второй аргумент не обязателен
token = order.pop('session_token')
print(f'Извлечён служебный токен: {token}')

# Если ключа может не быть, ставим страховку (None или 0), чтобы не упасть с KeyError
promo_discount = order.pop('promo_code', 0)
print(f'Скидка по промокоду: {promo_discount}')

# 2. БЕЗОПАСНОЕ УДАЛЕНИЕ В ЦИКЛЕ (используем отдельный список, а не сам словарь)
items_to_remove = ['cola', 'burgers']

for item in items_to_remove:
    removed_qty = order.pop(item, None)  # None спасёт, если 'burgers' нет в заказе
    if removed_qty is not None:
        print(f'Удалена позиция: {item} ({removed_qty} шт.)')

# 3. МЕТОД .keys(): нужен, когда требуется именно список ключей (например, для индексов)
remaining_keys = list(order.keys())
print(f'Оставшиеся ключи в заказе: {remaining_keys}')

# 4. МЕТОД .clear(): полная очистка словаря (сброс временного кэша)
order.clear()
print(f'Заказ после очистки: {order}')
