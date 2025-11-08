1
# name = "Иван"
# age = 13
# height = 1.60
# is_student = True
# print(name, type(name))
# print(age, type(age))
# print(height, type(height))
# print(is_student, type(is_student))
2
# text = "  Hello, World!  "
# text = text.strip().lower().replace(",", "-")
# print("Итоговая строка:", text)
# print("Длина строки:", len(text))
3
# n = int(input("Введите число: "))
# if n == 0:
#     print("Это ноль")
# elif n % 2 == 0:
#     print("Чётное")
# else:
#     print("Нечётное")
4
# for i in range(1, 11):
#     print(i**2)
5
# s = 0
# i = 1
# while i <= 100:
#     s += i
#     i += 1
# print(s)
6
# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

# print(fruits[0])         
# print(fruits[-1])        

# fruits[1] = "orange"     
# fruits.append("grape")   
# fruits.remove("kiwi")    
# fruits.sort()            

# print(fruits)
6
# numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# print(numbers[:5])       
# print(numbers[-3:])      
# print(numbers[::2])      
# print(numbers[::-1]) 
7
# t = (1, 2, 3)
# l = list(t)
# l[0] = 10
# t = tuple(l)
# print(t)
8
# book = {
#     "title": "1984",
#     "author": "George Orwell",
#     "year": 1949
# }

# print(book["title"])
# print(book["author"])

# book["pages"] = 328
# del book["year"]

# print("author" in book)
# print(book)
9
# def greet(name):
#     """Выводит приветствие с именем"""
#     print(f"Привет, {name}!")

# greet("Анна")
# greet("Макс")
# greet("Лена")
10
# def process(numbers):
#     f = [x for x in numbers if x % 2 == 0]
#     a = sum(f) / len(f) if f else 0
#     return {
#         "original": numbers,
#         "filtered": f,
#         "average": a
#     }

# print(process([1, 2, 3,4,5,6]))
1
class Person:
    def _init_(self, name, age):
        self.name = name
        self.age = age 

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if isinstance(value, int) and 0 <= value <= 150:
            self._age = value
        else:
            raise ValueError("Возраст должен быть целым числом от 0 до 150")

    def greet(self):
        return f"Привет, меня зовут {self.name}, мне {self.age} лет."
2
class Employee(Person):
    def _init_(self, name, age, position):
        super()._init_(name, age)
        self.position = position

    def greet(self):
        return f"Здравствуйте, я {self.position} по имени {self.name}, мне {self.age} лет."

    def work(self):
        return f"Я работаю как {self.position}"


