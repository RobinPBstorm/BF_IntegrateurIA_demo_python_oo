from abc import abstractmethod

class Personne:
    def dire_bonjour(self):
        print("dire bonjour")

    # mauvaise pratique: intégrer des méthodes abstraites 
    # dans des classes concrètes

    @abstractmethod
    def parler(self):
        pass

if __name__ == "__main__":
    personne = Personne()
    personne.dire_bonjour()
    personne.parler()