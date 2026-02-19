class Duck:
    def sound(self):
        print("Quack Quack")

class Dog:
    def sound(self):
        print("Woof Woof")

def make_sound(animal):
    animal.sound()   # doesn’t care about type

make_sound(Duck())   # Quack Quack
make_sound(Dog())    # Woof Woof