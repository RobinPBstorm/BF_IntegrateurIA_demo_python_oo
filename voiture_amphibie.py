from bateau import Bateau
from voiture import Voiture

class VoitureAmphibie(Voiture, Bateau):
    def __init__(self, nb_roue, couleur, tirant_eau):
        Voiture.__init__(self,nb_roue)
        Bateau.__init__(self, couleur, tirant_eau)

    def accelerer(self, est_sur_eau, acceleration=50):
        if est_sur_eau:
            Bateau.accelerer(self,acceleration)
        else:
            Voiture.accelerer(self, acceleration)

    def __str__(self):
        return Voiture.__str__(self)

if __name__ == "__main__":
    voiture_amphibie = VoitureAmphibie(4,"bleue", 0.5)
    print(voiture_amphibie.tirant_eau)
    print(voiture_amphibie)

    voiture_amphibie.accelerer(False)
    print(voiture_amphibie.vitesse)

    #print(VoitureAmphibie.__mro__)