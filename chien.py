from abc import abstractmethod

from animal import Animal

class Chien(Animal):
    def __init__(self, nom):
        super().__init__(nom)

    def crier(self):
        return "aboyer"

    @abstractmethod
    def test():
        print("ok")



    

if __name__ == "__main__":
    chien = Chien("Médor")
    print(chien.nom)