class Add :
    def add(self,*args):
        return sum(args)

math = Add()
print(math.add(1,2))
print(math.add(2,4,5))
print(math.add(1,2,3,4,5,6,7,8,9))