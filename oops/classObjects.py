class summa: # class
    def __init__(self): # initalisation constructor
        print("class initated")
    def iruka(self): # method
        print("summa iruka pa ")

class car:
    def __init__(self,name,color,year):
        self.name = name
        self.color = color
        self.year = year
    def carColor(self):
        print(f"The car color is {self.color}")
    def modelYear(self):
        print(f"the car launched in {self.year}")
    def horn(self):
        print(f"{self.name} horns !!!")


# supra = car("jarvis","red",1967)
# print(supra.name)
# print(supra.color)
# print(supra.year)
#
# supra.carColor()
# supra.modelYear()
# supra.horn()

# veti = summa() # object creation
# veti.iruka() # method calling