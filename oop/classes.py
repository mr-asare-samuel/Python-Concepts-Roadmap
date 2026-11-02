from dataclasses import dataclass
from abc import ABC, abstractmethod
import math

@dataclass
class Animal:
    name:str
    years: int
    origin: str
    destination: str

    @property
    def get_info(self):
        return f"Hello, {self.name}, you are welcome to {self.destination}"


dog = Animal("Luca", 4, "Nabraska", "Ashvill")

print(dog.get_info)


@dataclass
class Shape(ABC):
    @abstractmethod
    def area(self):
        ...

    @abstractmethod
    def perimeter(self):
        ...

    def describe(self):
        # a normal method, children get it for free
        return f"{type(self).__name__}: area={self.area():.2f}, perimeter={self.perimeter():.2f}"



class Square(Shape):
    def __init__(self, side):
        self.side = side
    
    @property
    def area(self):
        return self.side * 2

    @property
    def perimeter(self):
        return 4 * self.side



class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    @property
    def area(self):
        return math.pi * self.radius ** 2

    @property
    def perimeter(self):
        return 2 * math.pi * self.radius



sq = Square(2)
print(sq.area)
print(sq.perimeter)


cir = Circle(8)
print(cir.area)
print(cir.perimeter)



"""

Inheritance: `class Dog(Animal):` means Dog IS-A Animal. Dog gets every
field and method Animal has for free (name, years, origin, destination,
get_info), without retyping any of it.

Since Animal is a @dataclass, Dog needs @dataclass too if it wants to
ADD its own field (breed) -- that's what generates Dog's __init__,
accepting all of Animal's fields plus the new one. New fields with a
default (breed: str = "Unknown") must come after the inherited fields,
which is automatic here since Animal's fields have no defaults.

Overriding get_info below is polymorphism: Dog provides its OWN version
of a method Animal already defines. Code that calls `.get_info` doesn't
need to know whether it has an Animal or a Dog -- each type answers in
its own way. `super().get_info` inside the override calls Animal's
original version first, so Dog's version builds on top of it instead of
duplicating it.

"""



@dataclass
class Dog(Animal):
    breed: str = "Unknown"

    @property
    def get_info(self):
        return f"{super().get_info} Woof! I'm a {self.breed}."

    def bark(self):
        return f"{self.name} says Woof!"


rex = Dog("Rex", 2, "Ashville", "Nabraska", breed="Labrador")
print(rex.get_info)
print(rex.bark())
print(isinstance(rex, Animal))   # True -- a Dog IS an Animal
print(isinstance(dog, Dog))      # False -- but not every Animal is a Dog