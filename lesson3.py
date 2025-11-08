# class Cat:
#     def __init__(self, name):
#         self.name = name
# cat1 = Cat('Мурзик')


# def hello(name):
#     print(f'Hello {name}')
# hello('Rinat')

# class Cat:
#     def __init__(self,name,color):
#         self.name = name
#         self.color = color
# cat1 = Cat('Барсик', 'серый')
# cat2 = Cat('Чайзер', 'рыжий') 

# print(cat1.name, cat1.color)
# print(cat2.name, cat2.color)

# class Human:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
# human = Human('Лёха', '15')

# print(human.name, Human.age )

# class Car:
#     def __init__(self, brand, year):
#         self.brand = brand
#         self.year = year

#     def start(self):
#         print(f'Машина {self.brand} завелась!')

        
# car = Car('Мурзик', '2025')
# print(car.brand, car.year)
# car.start()

# class Cat:
#     def __init__(self, name, color):
#         self.name = name
#         self.color = color
    
#     def meow(self):
#         print(f'{self.name} говорит: МЯУ!')

# cat = Cat('VENOM', 'синий')
# print(cat.name, cat.color) 
# cat.meow()

# class Cat:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price
    
#     def introduce(self):
#         print(f'Товар: {self.name}, Цена:{self.price} сом')

# cat = Cat('VENOM', '2451235')
# print(cat.name, cat.price) 
# cat.introduce()

'''class Calculator:
    def add(self, first, second):
        return first + second
    
calculator = Calculator()
print(calculator.add(1, 343234))'''

'''class Calculator:
    def subtract(self, first, second):
        return first - second
    
calculator = Calculator()
print(calculator.subtract(1, 343234))'''

'''class Calculator:
    def multiply(self, first, second):
        return first * second
    
calculator = Calculator()
print(calculator.multiply(1.5, 343))'''

'''class Calculator:
    def divide(self, first, second):
        if second == 0:
            return 'Ошибка деление на ноль'
        return first / second
    
calculator = Calculator()
print(calculator.divide(2, 2))'''

'''class Calculator:
    def square(self, first):
        return first ** 2
    
calculator = Calculator()
print(calculator.square(6))'''

'''class Calculator:
    def power(self, first, second):
        return first ** second
    
calculator = Calculator()
print(calculator.power(6, 25))'''

'''class SmartCalculator:
    def add(self, first_number, second_number):
        return first_number + second_number

    def subtract(self, first_number, second_number):
        return first_number - second_number

    def multiply(self, first_number, second_number):
        return first_number * second_number

    def divide(self, first_number, second_number):
        if second_number == 0:
            return "Ошибка: деление на ноль"
        return first_number / second_number

    def square(self, number):
        return number ** 2

    def power(self, base, exponent):
        return base ** exponent

    def modulus(self, first_number, second_number):
        return first_number % second_number

calculator = SmartCalculator()

print(calculator.add(5, 3))        
print(calculator.subtract(10, 4))   
print(calculator.multiply(2, 6))    
print(calculator.divide(10, 2))     
print(calculator.divide(10, 0))     
print(calculator.square(5))         
print(calculator.power(2, 4))       
print(calculator.modulus(10, 3)) '''

'''class CafeOrder:
    def __init__(self):
        self.order = {}

    def add_item(self, name, price, quantity):
        if name in self.order:
            self.order[name][1] += quantity
        else:
            self.order[name] = [price, quantity]
        print(f"{name} добавлен.")

    def remove_item(self, name):
        if name in self.order:
            del self.order[name]
            print(f"{name} удалён.")
        else:
            print("Товар не найден.")

    def total_sum(self):
        total = sum(p * q for p, q in self.order.values())
        print(f"Сумма: {total}")
        return total'''

'''class Animal:  #Родительский класс
    def breathe(self):
        print('Я дышу')

class Dog(Animal): 
    pass

dog = Dog()
dog.breathe()'''

'''class Device:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def show_info(self):
        print(f"{self.brand} {self.model} ({self.year})")'''


'''class Laptop(Device):z
    def __init__(self, brand, model, year, ram):
        self.brand = brand
        self.model = model
        self.year = year
        self.ram = ram

    def run_program(self, program_name):
        print(f"Запуск программы {program_name} на {self.model}")'''


'''class Device:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def show_info(self):
        print(f"{self.brand} {self.model} ({self.year})")


class Laptop(Device):
    def __init__(self, brand, model, year, ram):
        self.brand = brand
        self.model = model
        self.year = year
        self.ram = ram

    def run_program(self, program_name):
        print(f"Запуск программы {program_name} на {self.model}")


class Printer(Device):
    def __init__(self, brand, model, year, is_color):
        self.brand = brand
        self.model = model
        self.year = year
        self.is_color = is_color

    def print_document(self, doc_name):
        print(f"Печать документа {doc_name} на принтере {self.model}")


l1 = Laptop("HP", "EliteBook", 2020, 16)
p1 = Printer("Canon", "LBP6030", 2019, False)

l1.run_program("Visual Studio Code")

print("---")

p1.print_document("Отчет.pdf")'''
'''
**Индексация** - это обращение к конкретному элементу в строке или списке по его номеру (индексу)
Нумерация начинается с **0**

Если строка - как слово из букв, то каждая буква имеет номер. НапримерЖ
"chat" -> c (0), h (1), a (2), t (3)
'''

