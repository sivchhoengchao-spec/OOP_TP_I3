from abc import ABC , abstractmethod 

class Animal(ABC):

    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):

    def sound(self):
        print("Dog: Woof Woof!")

class Cat(Animal):

    def sound(self):
        print("Cat: Meow Meow!")


class Cow(Animal):

    def sound(self):
        print("Cow: Moo Moo!")


class Duck(Animal):

    def sound(self):
        print("Duck: Quack Quack!")


class Lion(Animal):

    def sound(self):
        print("Lion: Roar Roar!")



def make_sound(animal):
    animal.sound()

animals = [
    Dog(),
    Cat(),
    Cow(),
    Duck(),
    Lion()
]

for animal in animals:
    make_sound(animal)

