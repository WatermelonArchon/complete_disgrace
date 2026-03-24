import math
class Vector: 
    def __init__(self, *args):
        if len(args) == 1 and type(args[0]) in (list, tuple):
            self.k = list(args[0])
        else:
            self.k = list(args)
    
    def __str__(self):
        return f"({', '.join(map(str, self.k))})" 
    def __repr__(self):
        return f"Vector({', '.join(map(str, self.k))})"
  
    def __add__(self, other): # Сложение векторов
        if len(self.k) != len(other.k):
            print('Размерности векторов не совпадают')
        new = []
        for i in range(len(self.k)):
            new.append(self.k[i] + other.k[i])
        return Vector(*new)

    def __sub__(self, other): # Вычитание векторов 
        if len(self.k) != len(other.k):
            print('Размерности векторов не совпадают')
        new= []
        for i in range(len(self.k)):
            new.append(self.k[i] - other.k[i])
        return Vector(*new)

    def __mul__(self, other): # Умножение
            new = []
            for k in self.k:
                new.append(k * other)
            return Vector(*new)
    
    def __rmul__(self, number):# Умножение на число
        return self.__mul__(number)

    def __truediv__(self, number): # Деление вектора на число
            if number == 0:
                print('Деление на ноль')
            new = []
            for k in self.k:
                new.append(k / number)  
            return Vector(*new)
    
    def __neg__(self): # Унарный минус: -v
        new = []
        for k in self.k:
            new.append(-k)
        return Vector(*new)

    def __abs__(self): # Длина вектора  
        s = 0
        for k in self.k:
            s += k* k
        return s ** 0.5
    
    def __eq__(self, other): # Проверка равенства
        if type(other) != Vector:
            return False
        return self.k == other.k

    def __ne__(self, other): # Проверка неравенства 
        return not self.__eq__(other)

    def __hash__(self): #Хеш
        return hash(tuple(self.k))

    def __getitem__(self, index): # Обращение к координате по индексу
        return self.k[index]

    def __setitem__(self, index, value): # Изменение координаты по индексу
        self.k[index] = value

    def __len__(self): # Размерность вектора (кол-во координат)  
        return len(self.k)

    def __iter__(self): # Итерация по координатам
        return iter(self.k)
    
    def __contains__(self, item): #Проверка наличия числа в векторе
        return item in self.k

    def dot(self, other): # Скалярное произведение 
        if len(self.k) != len(other.k):
            print('Размерности векторов не совпадают')
        s = 0
        for i in range(len(self.k)):
            s += self.k[i] * other.k[i]
        return s

    def copy(self): # Копирование вектора
        return Vector(*self.k)
    