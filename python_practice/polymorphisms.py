# class Animal:
#
#     def move(self):
#         print("Animal's move")
#
#     def sound(self):
#         print("Animal's sound")
#
# class Dog(Animal):
#
#     #@override
#     def move(self):
#         print("Dog's run")
#
#     def sound(self):
#         print("Dog's bark")
#
# class Duck(Animal):
#
#

#     def __init__(self):
#         print("second init")
#
#     #override
#     def move(self):
#         print("Duck's swim")
#
#     def eat(self):
#         print("Duck's eat")
#
#     def eat(self, value=None):
#         print("Duck's eat", value)
#
#
# duck=Duck()
# dog=Dog()
# dog.move()
# duck.move()
# duck.eat()
#

# class Animal:
#     def Sound(self):
#         print("Animal make sound")
# class Dog(Animal):
#     def Sound(self):
#         print("Dog make bark")
#
# class Cat(Animal):
#     def Sound(self):
#         print("Cat make Meow")
#
# for a in[Animal(),Dog(),Cat()]:
#     a.Sound()
#
class Vehicle:
    def Part(self):
        print("Part of the vehicle")

class Car(Vehicle):
    def Part(self):
        print("part of a car is seats")

class Motorcycle(Vehicle):
    def Part(self):
        print("Part of the motorcycle is stering")
class truck(Vehicle):
    def Part(self):
        print("part of a truck is running")
for a in [Car(),Motorcycle(),truck()]:
    a.Part()
