# class Animal:
#     def speak(self):
#         print("Животное издаёт звук")

# class Dog(Animal):
#     def speak(self):
#         print("Собака лает")

# a = Animal()
# d = Dog()

# a.speak()
# d.speak()

# class Person:
#     def _init_(self, name, age):
#         self.name = name
#         self.age = age
#         self.info()

#     def info(self):
#         print(f"Имя: {self.name}, Возраст: {self.age}")

# class Student(Person):
#     def _init_(self, name, age, grade):
#         self.name = name
#         self.age = age
#         self.grade = grade
#         self.info()

#     def info(self):
#         print(f"Имя: {self.name}, Возраст: {self.age}, Класс: {self.grade}")

# Person("Аня", 30)
# Student("Вася", 16, "10Б")

# class Vehicle:
#     def _init_(self, brand, year):
#         self.brand = brand
#         self.year = year
#         self.info()

#     def info(self):
#         print(f"Марка: {self.brand}, Год: {self.year}")

# class Car(Vehicle):
#     def _init_(self, brand, year, doors):
#         self.brand = brand
#         self.year = year
#         self.doors = doors
#         self.info()

#     def info(self):
#         print(f"Марка: {self.brand}, Год: {self.year}, Дверей: {self.doors}")

# Car("BMW X7",  2019,4)

# import math

# class Shape:
#     def area(self):
#         return 0


# class Circle(Shape):
#     def _init_(self, radius):
#         self.radius = radius

#     def area(self):
#         return math.pi * (self.radius ** 2)


# class Rectangle(Shape):
#     def _init_(self, width, height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height

# sh = Shape()
# print("Фигура:", sh.area())  

# circle = Circle(5)
# print("Круг:", circle.area())  

# rect = Rectangle(4, 6)
# print("Прямоугольник:", rect.area())

# import math
# class Shape:
#     def area(self):
#         return 0


# class Circle(Shape):
#     def _init_(self, radius):
#         self.radius = radius


#     def area(self):
#         return math.pi * self.radius ** 2




# class Rectangle(Shape):
#     def _init_(self, width, height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height


# def total_area(shapes):
#     return sum(shape.area() for shape in shapes)



# shapes = [Circle(5, 8), Rectangle(2, 3)]
# print(total_area(shapes))
