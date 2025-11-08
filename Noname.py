'''class Transport:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed
    
    
    def show_info(self):
        print(f'Машина {self.brand}. Машина разгоняется до {self.speed}')
    
transport = Transport('bmw x7 xdrive 40i', 'трёхсот км/ч ')

transport.show_info()

class Car(Transport):   '''

'''lass Device:
    def __init__(self, brand, year): self.brand = brand; self.year = year
    def show_info(self): print(f"{self.brand}, {self.year}")

class Phone(Device):
    def __init__(self, brand, year, cam): super().__init__(brand, year); self.cam = cam
    def show_info(self): print(f"{self.brand}, {self.year}, камера: {self.cam} МП")

class Laptop(Device):
    def __init__(self, brand, year, ram): super().__init__(brand, year); self.ram = ram
    def show_info(self): print(f"{self.brand}, {self.year}, ОЗУ: {self.ram} ГБ")

phone = Phone("iPhone", 2024, 48)
laptop = Laptop("HP", 2023, 16)
phone.show_info()
laptop.show_info()'''

'''class Person:
    def __init__(self, name, age): self.name = name; self.age = age
    def introduce(self): print(f"Меня зовут {self.name}, мне {self.age} лет")

class Student(Person):
    def __init__(self, name, age, grade): super().__init__(name, age); self.grade = grade
    def introduce(self): print(f"Я ученик {self.grade} класса, меня зовут {self.name}")

class Teacher(Person):
    def __init__(self, name, age, subject): super().__init__(name, age); self.subject = subject
    def introduce(self): print(f"Я учитель {self.subject}, меня зовут {self.name}")

s = Student("Алиса", 12, 7)
t = Teacher("Иван", 40, "математики")
s.introduce()
t.introduce()'''

'''class Animal:
    def __init__(self, name): self.name = name
    def make_sound(self): pass

class Dog(Animal):
    def make_sound(self): print("Гав-гав")

class Cat(Animal):
    def make_sound(self): print("Мяу")

Dog("Шарик").make_sound()
Cat("Мурка").make_sound()'''

'''class Player:
    def __init__(self, username, level): self.username = username; self.level = level

class Warrior(Player):
    def __init__(self, username, level, weapon): super().__init__(username, level); self.weapon = weapon
    def show_stats(self): print(f"{self.username}, ур: {self.level}, оружие: {self.weapon}")

class Mage(Player):
    def __init__(self, username, level, mana): super().__init__(username, level); self.mana = mana
    def show_stats(self): print(f"{self.username}, ур: {self.level}, мана: {self.mana}")

w = Warrior("Slayer", 15, "меч")
m = Mage("Wizard", 20, 120)
w.show_stats()
m.show_stats()'''
