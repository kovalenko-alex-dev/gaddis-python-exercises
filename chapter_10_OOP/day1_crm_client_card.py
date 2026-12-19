# Моделирование строки клиентской базы (подготовка к работе с таблицами)

class ClientCard:
    def __init__(self, client_id, name, balance, credit_limit=500.0):
        self.client_id = client_id
        self.name = name
        self.balance = balance
        self.credit_limit = credit_limit
        # Вычисляемое поле: общая доступная сумма для закупок
        self.total_available = balance + credit_limit
        self.is_active = True


# Создаём две независимые записи клиентов
client_1 = ClientCard("CL-001", "TechCorp", 1200.0)
client_2 = ClientCard("CL-002", "AlphaRetail", 150.0, credit_limit=200.0)

# Имитируем пополнение баланса первого клиента и пересчёт доступного лимита
client_1.balance += 300.0
client_1.total_available = client_1.balance + client_1.credit_limit

# Блокируем второго клиента по условию низкого баланса
if client_2.balance < 200.0:
    client_2.is_active = False

print(f"Клиент: {client_1.name} ({client_1.client_id}) | Доступно: {client_1.total_available} | Активен: {client_1.is_active}")
print(f"Клиент: {client_2.name} ({client_2.client_id}) | Доступно: {client_2.total_available} | Активен: {client_2.is_active}")
