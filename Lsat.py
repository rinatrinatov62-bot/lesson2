# class Animal:
#     def sound(self):
#         print("Животное издает звук")

# a = Animal()
# a.sound()

# class Animal:
#     def sound(self):
#         print("Животное издает звук")

# class Dog(Animal):
#     def sound(self):
#         print("Собака лает")

# Dog().sound()

# class Animal:
#     def sound(self):
#         print("Животное издает звук")

# class Dog(Animal):
#     def sound(self):
#         print("Собака лает")

# class Cat(Animal):
#     def sound(self):
#         print("Кошка мяукает")

# def make_sound(animal):
#     animal.sound()

# make_sound(Dog())
# make_sound(Cat())

# class Animal:
#     def sound(self):
#         print("Животное издает звук")

# class Dog(Animal):
#     def sound(self):
#         print("Собака лает")

# class Cat(Animal):
#     def sound(self):
#         print("Кошка мяукает")

# animals = [Dog(), Cat(), Dog()]

# for a in animals:
#     a.sound()

# class Animal:
#     def sound(self):
#         print("Животное издает звук")

# class Dog(Animal):
#     def sound(self):
#         print("Собака лает")

# class Cat(Animal):
#     def sound(self):
#         print("Кошка мяукает")

# class Bird(Animal):
#     def sound(self):
#         print("Птица чирикает")
#     def fly(self):
#         print("Птица летит")

# animals = [Dog(), Cat(), Bird()]

# for a in animals:
#     a.sound()
#     if hasattr(a, 'fly'):
#         a.fly()

# class Animal:
#     def sound(self):
#         print("Животное издает звук")

# class Dog(Animal):
#     def sound(self):
#         print("Собака лает")

# class Cat(Animal):
#     def sound(self):
#         print("Кошка мяукает")

# class Bird(Animal):
#     def sound(self):
#         print("Птица чирикает")

# class Zoo:
#     def _init_(self):
#         self.animals = []

#     def add_animal(self, a):
#         self.animals.append(a)

#     def show_sounds(self):
#         for a in self.animals:
#             a.sound()

# z = Zoo()
# z.add_animal(Dog())
# z.add_animal(Cat())
# z.add_animal(Bird())
# z.show_sounds()

# class Dog:
#     def sound(self): print("МЯУ!")
# class Cat:
#     def sound(self): print("UFC")

# def make_sound(animal):
#     animal.sound()

# def greet(name):
#     print(f'Приет, {name}')

# class Calculator:
#     def add(self, a, b):
#         return a + b



'''HOME WORK'''
'''1'''
# class Animal:
#     def sound(self):
#         print("Животное издает звук")

# animal = Animal()
# animal.sound()
'''2'''
# class Animal:
#     def sound(self):
#         print("Животное издает звук")

# class Dog(Animal):
#     def sound(self):
#         print("Собака лает")

# dog = Dog()
# dog.sound()
'''3'''
# class Animal:
#     def sound(self):
#         print("Животное издает звук") 

# class Dog(Animal):
#     def sound(self):
#         print("Собака лает")

# class Cat(Animal):
#     def sound(self):
#         print("Кошка мяукает")

# class Cow(Animal):
#     def sound(self):
#         print("Корова мычит")

# def make_sound(animal):
#     animal.sound()
# make_sound(Dog())
# make_sound(Cat())
# make_sound(Cow())
'''4'''
# class Animal:
#     def sound(self):
#         print("Животное издает звук")

# class Dog(Animal):
#     def sound(self):
#         print("Собака лает")

# class Cat(Animal):
#     def sound(self):
#         print("Кошка мяукает")

# class Cow(Animal):
#     def sound(self):
#         print("Корова мычит")

# animals = [Dog(), Cat(), Cow()]

# for a in animals:
#     a.sound()
'''5'''
# class Square:
#     def _init_(self, s):
#         self.s = s
#     def area(self):
#         print(self.s * self.s)

# class Circle:
#     def _init_(self, r):
#         self.r = r
#     def area(self):
#         print(3.14 * self.r * self.r)

# sq = Square(4)
# cr = Circle(3)

# sq.area()
# cr.area()
'''6'''
# class Square:
#     def _init_(self, s):
#         self.s = s
#     def area(self):
#         return self.s * self.s

# class Circle:
#     def _init_(self, r):
#         self.r = r
#     def area(self):
#         return 3.14 * self.r * self.r

# def print_area(shape):
#     print(shape.area())

# sq = Square(4)
# cr = Circle(3)

# print_area(sq)
# print_area(cr)

# class Animal:
#     def sound(self):
#         print("Животное издает звук")

# class Dog(Animal):
#     def sound(self):
#         print("Собака лает")

# class Cat(Animal):
#     def sound(self):
#         print("Кошка мяукает")

# class Cow(Animal):
#     def sound(self):
#         print("Корова мычит")
'''7'''
# class Zoo:
#     def _init_(self):
#         self.animals = []

#     def add_animal(self, a):
#         self.animals.append(a)

#     def make_all_sounds(self):
#         for a in self.animals:
#             a.sound()

# z = Zoo()
# z.add_animal(Dog())
# z.add_animal(Cat())
# z.add_animal(Cow())
# z.make_all_sounds()





