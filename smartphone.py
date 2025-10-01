# Assignment 1: Smartphone Class with Inheritance

class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")

    def info(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage."


# Inheritance (Smartphone -> GamingPhone)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)
        self.gpu = gpu
    
    def play_game(self, game):
        print(f"{self.brand} {self.model} is playing {game} with {self.gpu} GPU 🎮")


# Create objects
phone1 = Smartphone("Samsung", "Galaxy S23", 256)
phone2 = GamingPhone("Asus", "ROG 6", 512, "Adreno 730")

# Use methods
print(phone1.info())
phone1.call("08012345678")

print(phone2.info())
phone2.play_game("Call of Duty")
