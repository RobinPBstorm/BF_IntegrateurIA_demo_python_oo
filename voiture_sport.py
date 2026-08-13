from voiture import Voiture

class VoitureSport(Voiture):
    def __init__(self, nb_roue, a_turbo = False, couleur = 'blanc'):
        self.a_turbo = a_turbo
        super().__init__(nb_roue, couleur)

    def accelerer(self, acceleration=100):
        if acceleration <= 50:
            acceleration = 50
        # fait appel à accelerer du parent (Voiture)
        super().accelerer(acceleration)

if __name__ == "__main__":
    voiture_sport = VoitureSport(4)
    print(voiture_sport.id, voiture_sport.nb_roue)

    voiture_sport.accelerer(5)
    print(voiture_sport.vitesse)

    voiture_sport.deccelerer()
    print(voiture_sport.vitesse)