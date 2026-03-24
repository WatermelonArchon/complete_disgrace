import math
from Vector import Vector

print("Введите координаты первого вектора через пробел:")
k_2 = input().split()
v1 = Vector(*[float(x) for x in k_2])

print("Введите координаты второго вектора через пробел:")
k_1 = input().split()
v2 = Vector(*[float(x) for x in k_1])

print(f"Вектор A = {v1}") # Вывод
print(f"Вектор B = {v2}")
print(f"Размерность A: {len(v1)}")
print(f"Размерность B: {len(v2)}")

size = (len(v1) == len(v2))
if not size:
    print("Из-за разной размерности векторов некоторые операции не выполняются\n")

print('Сумма векторов:')
if size:
        print(f"{v1} + {v2} = {v1 + v2}")
else:
    print('Размерности векторов не совпадают')

print('\nРазность векторов:')
if size:
    print(f"Первый минус второй: {v1 - v2}")
    print(f"Второй минус первый: {v2 - v1}")
else:
    print('Размерности векторов не совпадают')

print('\nУмножение на число:')
a = int(input('Введите число на которое умножать: '))
print(f"{v1} * {a} = {v1 * a}")
print(f"{v2} * {a} = {v2 * a}")
# демонстрация __rmul__
print(f"{a} * {v1} = {a * v1}")  

print("\nДеление на число:")
b = int(input('Введите число на которое нужно разделить: '))
print(f"{v1} / {b} = {v1 / b}")
print(f"{v2} / {b} = {v2 / b}")


print('\nУнарный минус:')
print(f"-{v1} = {-v1}")
print(f"-{v2} = {-v2}")

print('\nДлина вектора:')
print(f"|{v1}| = {abs(v1)}")
print(f"|{v2}| = {abs(v2)}")

print("\n Скалярное произведение:")
if size:
    print(f"{v1} · {v2} = {v1.dot(v2)}")
    print(f"через оператор *: {v1 * v2})")
else:
    print('Размерности векторов не совпадают')

print(f"\n Угол между векторами:")
if size:
        sc = v1.dot(v2)
        len1 = v1.__abs__()
        len2 = v2.__abs__()
         
        if len1 == 0 or len2 == 0:
            print(f"Один из векторов нулевой")
        else:
            cos= sc / (len1 * len2)
            # Ограничиваем из-за ошибок округления
            cos= max(-1, min(1, cos))
            rad = math.acos(cos)
            deg = rad * 180 / math.pi
            print(f" Угол между {v1} и {v2}:")
            print(f"{rad:.4f} радиан")
            print(f"{deg:.2f} градусов")
else:
        print('Размерности векторов не совпадают')

print("\n Расстояние между векторами:")
if size:
    diff = v1 - v2
    distance = abs(diff)
    print(f"Расстояние между {v1} и {v2} = {distance:.4f}")
else:
    print('Размерности векторов не совпадают')

print("\n Нормализация (единичный вектор):")
if abs(v1) > 0:
    norm = v1 / abs(v1) 
    print(f"Нормализованный {v1} = {norm}")
    print(f"Его длина = {abs(norm)}")
else:
    print('Нулевой вектор А')

if abs(v2) > 0:
    norm = v2 / abs(v2)
    print(f"Нормализованный {v2} = {norm}")
    print(f"Его длина = {abs(norm):.4f}")
else:
    print("Нулевой вектор B")

print("\n Сравнение векторов:")
print(f"{v1} == {v2} -> {v1 == v2}")
print(f"{v1} != {v2} -> {v1 != v2}")
print(f"{v1} == {v1} -> {v1 == v1}")


print("\nДоступ по индексу:")
if len(v1) > 0:
    print(f"Первая координата {v1}: v1[0] = {v1[0]}")
if len(v2) > 0:
    print(f"Первая координата {v2}: v2[0] = {v2[0]}")

print("\nИзменение координаты:")
v1_copy = v1.copy()
print(f"Было: {v1_copy}")
v1_copy[0] = 777
print(f"После v1_copy[0] = 777: {v1_copy}")
print(f"Оригинал не изменился: {v1}")

print("\n Итерация по координатам:")
print(f"Координаты {v1}: ", end="")
for k in v1:
    print(f"{k} ", end="")
print()
print(f"Координаты {v2}: ", end="")
for k in v2:
    print(f"{k} ", end="")
print()

print("\nПроверка вхождения числа в вектор:")
if len(v1) > 0:
    test = v1[0]
    print(f"{test} in {v1} -> {test in v1}")
    print(f"999 in {v1} -> {999 in v1}")

print("\n Хеш-значение и использование в словаре:")
print(f"hash({v1}) = {hash(v1)}")
print(f"hash({v2}) = {hash(v2)}")
d = {v1:"первый вектор", v2: "второй вектор"}
print(f"Словарь с ключами-векторами: {d}")
print(f"d[{v1}] = {d[v1]}")

print("\n Представление для отладки:")
print(f"repr({v1}) = {repr(v1)}")
print(f"repr({v2}) = {repr(v2)}")
print(f"Можно создать вектор так: {repr(v1)}")