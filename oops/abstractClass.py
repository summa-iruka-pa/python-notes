from abc import ABC , abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def name(self,name):
        print(f"My name is {name}")
    @abstractmethod
    def move(self):
        print("move")


class Car(Vehicle):
    def move(self):
        print("car is moving")

car = Car()
car.move()
car.name("supra")