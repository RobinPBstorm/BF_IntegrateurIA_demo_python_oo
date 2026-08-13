from abc import ABC, abstractmethod

class Animal(ABC):
    def __init__(self, nom):
        self.__nom = nom

    @property
    def nom(self):
        return self.__nom

    # Mavaise pratique de l'héritage de ABC 
    # sans aucune méthode abstraite

    @abstractmethod
    def crier(self):
        pass
    

if __name__ == "__main__":
    animal = Animal("Médor")
    print(animal.nom)