# Практика по главе 9: Словари (dict)
# Основные методы, паттерн счетчика и безопасный разбор JSON для ботов и парсеров

# 1. Паттерн «Счетчик частотности» (Frequency Counter)
levels = ['error', 'ok', 'error', 'ok', 'error']

# Базовый вариант через проверку ключа
counts = {}
for item in levels:
    if item in counts:
        counts[item] += 1
    else:
        counts[item] = 1

print(f"Базовый подсчет: {counts} | Уникальных типов: {len(counts)}")

# Профессиональный вариант в одну строку внутри цикла через .get()
fast_counts = {}
for item in levels:
    fast_counts[item] = fast_counts.get(item, 0) + 1

print(f"Через .get(): {fast_counts}")


# 2. Топ методов для работы со словарями
config = {'timeout': 10, 'retries': 3}

# .update() и оператор слияния | (Python 3.9+) — объединение настроек без изменения оригинала
user_config = {'timeout': 30, 'proxy': True}
final_config = config | user_config  # {'timeout': 30, 'retries': 3, 'proxy': True}

# .pop() — извлечь значение и сразу удалить ключ из словаря (второй аргумент защищает от KeyError)
use_proxy = final_config.pop('proxy', False)

# .setdefault() — группировка данных в списки без лишних проверок if
raw_items = [('еда', 'хлеб'), ('вода', 'сок'), ('еда', 'сыр')]
grouped = {}
for category, product in raw_items:
    grouped.setdefault(category, []).append(product)


# 3. Фишки для Telegram-ботов и парсеров
# Имитация сырого JSON-ответа от Telegram API (многие поля могут отсутствовать)
telegram_update = {
    "update_id": 1001,
    "message": {
        "from": {"id": 987654321, "first_name": "Алексей"},  # ключа 'username' нет
        "text": "/start"
    }
}

# Безопасное погружение по цепочке .get(..., {}) + моржовый оператор (:=)
if msg := telegram_update.get("message"):
    user = msg.get("from", {})
    user_id = user.get("id")
    username = user.get("username", "Аноним")  # Не упадет с KeyError, вернет дефолт
    
    # Метод .items() + генератор для быстрого логирования всех доступных полей юзера
    log_line = ", ".join(f"{k}={v}" for k, v in user.items())
    print(f"Лог юзера ({username}): {log_line}")


# 4. Защита от RuntimeError при удалении ключей в цикле
users_status = {"id_1": "active", "id_2": "banned", "id_3": "active"}

# Оборачиваем .items() в list(), чтобы создать копию пар и безопасно менять размер словаря
for uid, status in list(users_status.items()):
    if status == "banned":
        del users_status[uid]

print(f"Активные пользователи: {users_status}")
