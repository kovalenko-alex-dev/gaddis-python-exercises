# Тема 9.3: сериализация объектов (pickle)
import pickle

staff = {'Anna': 'HR', 'Tom': 'IT'}
salaries = [1000, 2000]

# ===== JUNIOR =====
f = open('staff.dat', 'wb')        # ловушка 1: только бинарный режим
pickle.dump(staff, f)              # ловушка 2: dump возвращает None
pickle.dump(salaries, f)           # один dump = один объект
f.close()

f = open('staff.dat', 'rb')
loaded = []
end = False
while not end:
    try:
        loaded.append(pickle.load(f))   # load возвращает объект: сохраняем
    except EOFError:                    # ловушка 3: конец файла
        end = True
f.close()

copy_staff = loaded[0]
copy_staff['Kate'] = 'HR'          # меняем копию
print(staff)                       # оригинал цел: {'Anna': 'HR', 'Tom': 'IT'}
print(copy_staff)
print(sum(loaded[1]))              # 3000

# ===== SENIOR =====
def load_all(path):
    """Читает все объекты из pickle-файла."""
    items = []
    with open(path, 'rb') as file:         # with: файл закроется сам
        while True:
            try:
                items.append(pickle.load(file))
            except EOFError:
                return items

with open('staff.dat', 'wb') as file:
    for obj in (staff, salaries):
        pickle.dump(obj, file)

staff2, salaries2 = load_all('staff.dat')  # распаковка по порядку записи
print(staff2 == staff, staff2 is staff)    # True False: равны, но это копия
# На практике для таблиц и обмена данными чаще берут json или csv
