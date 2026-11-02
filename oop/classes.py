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



