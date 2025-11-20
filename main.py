# RODIČOVSKÁ TŘÍDA
class Pocitac:
    def __init__(self, vyrobce, model, ram, uloziste, procesor):
        self.vyrobce = vyrobce
        self.model = model
        self.ram = ram
        self.uloziste = uloziste
        self.procesor = procesor

    # POLYMORFISMUS - metoda bude přepsána v dědictví
    def spustit(self):
        return f"{self.vyrobce} {self.model} se spouští"
    
        


# DĚDIČNOST 1 – Notebook
class Notebook(Pocitac):
    def __init__(self, vyrobce, model, ram, uloziste, procesor, vaha):
        super().__init__(vyrobce, model, ram, uloziste, procesor)
        self.vaha = vaha

    # přepsaná metoda (polymorfismus)
    def spustit(self):
        return f"Notebook {self.vyrobce} {self.model} se spouští na baterii."
    
 


# DĚDIČNOST 2 – Herní PC
class HerniPC(Pocitac):
    def __init__(self, vyrobce, model, ram, uloziste, procesor, grafika):
        super().__init__(vyrobce, model, ram, uloziste, procesor)
        self.grafika = grafika

    # přepsaná metoda (polymorfismus)
    def spustit(self):
        return f"Herní PC {self.vyrobce} {self.model} spouští herní režim."


# VYTVÁŘENÍ OBJEKTŮ
ntb = Notebook("Dell", "XPS 13", 16, "512GB SSD", "Intel i7", "1.2kg")
herni = HerniPC("MSI", "Dragon", 32, "1TB SSD", "AMD Ryzen 9", "RTX 4080")

# TEST POLYMORFISMU
print(ntb.spustit())
print(herni.spustit())
