class Minato:

    def __init__(self):
        print("yellow flash")
    def rasengaan(self):
        print("rasengaan!!!")
    def clan(self):
        print("Namikasi")


class Kushina:

    def __init__(self):
        print("Red Head")
    def clan(self):
        print("Uzumaki")


class Naruto(Minato,Kushina): # multiple inheritance
    def __init__(self):
        print("7th Hokage")

# naruto = Naruto()
# naruto.rasengaan()
# naruto.clan() # the clan of Minato is display because the python follows the method resolution order(MRO) the first declared parent class is Minato then the clan used it .


class Naruto(Minato): # single inheritance
    def __init__(self):
        print("7th hokage")
    pass

# naruto = Naruto()
# naruto.rasengaan()

class Boruto(Naruto): # multi level inheritance
    
    def __init__(self):
        print("the clan curse")

boruto = Boruto()
boruto.clan()