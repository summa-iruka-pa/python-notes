class shinobi:
    def __init__(self,name,clan,village):
        self.name = name
        self.clan = clan
        self.village = village

    def jutsu(self,jutsu_name):
        print(f"I can use {jutsu_name}")

class hidden_leaf_shinobi(shinobi):
    def __init__(self,name,clan):
        super().__init__(name,clan,village="hidden Leaf")
    def jutsu(self,jutsu_name):
        super().jutsu(jutsu_name)
        print("this is my jutsu")

naruto = hidden_leaf_shinobi("naruot","usumaki")
print(naruto.name)
print(naruto.clan)
print(naruto.village)

naruto.jutsu("rasingan")