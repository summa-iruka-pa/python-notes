
class summa:
    def __init__(self,name):
        self.name = name
        self._age = 18
        self.__year = 2025
    def vanakam(self):
        print("vanakam da mapla")
    def _theni(self):
        print(f"{self.name} mapla theni la irunthu")
    def __pottaPoriki(self):
        print(f"intha varusam {self.__year} da ")

belti = summa("shangar")

belti._theni()
belti._summa__pottaPoriki()