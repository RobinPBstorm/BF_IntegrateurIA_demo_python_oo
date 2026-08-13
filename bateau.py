class Bateau:
    def __init__(self, couleur, tirant_eau):
        self.vitesse = 0
        self.couleur = couleur
        self.tirant_eau = tirant_eau

    def accelerer(self, acceleration = 50):
        print("accélération depuis le bateau")
        self.vitesse += acceleration

    def __str__(self):
        return f"C'est un bateau"