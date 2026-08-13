import random


class ConstructeurPersonnage:
    def __init__(self):
        pass

    def donner_nom(self):
        self.nom = ConstructeurPersonnage.choisir_nom()
        return self.nom

    # ne donne pas self s'il est employé
    # depuis une instance
    @staticmethod
    def choisir_nom():
        noms = ["Daniel", "John", "Simon"]
        return noms[random.randint(0,len(noms)-1)]

if __name__ == "__main__":
    construct = ConstructeurPersonnage()
    print(construct.donner_nom())

    # implicitement fournit le self 
    # si pas marqué en @staticmethod  => error 
    print(construct.choisir_nom()) 
    print(ConstructeurPersonnage.choisir_nom())

    # self n'est pas tranmis => error
    #print(ConstructeurPersonnage.donner_nom())