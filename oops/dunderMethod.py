class Dunder:
    def __init__(self,a,b):
        self.a = a
        self.b = b
    def __str__(self):
        print(f"the values are {self.a} , {self.b}")

    def __len__(self):
        return len((self.a,self.b))

    def __add__(self):
        return self.a + self.b
    

