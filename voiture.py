# UpperCamelCase | PascalCase : convention de noammage
# sans espace 
# chaque mot commence par une majuscule
class Voiture:
    # attribut lié à la classe
    dernier_id = 1


    # constructeur de la classe: 
    # définir les valeurs des attributs de l'instance
    def __init__(self, nb_roue, couleur = 'blanc'):
        # attribut lié à une instance propre
        self.id = Voiture.dernier_id
        Voiture.dernier_id += 1

        # __ => privé
        self.__nb_roue = nb_roue
        self.couleur = couleur
        self.vitesse = 0

    @property
    def nb_roue(self):
        return self.__nb_roue

    @nb_roue.setter
    def nb_roue(self, nb_roue):
        if nb_roue < 0:
            print("nombre de roue invalide")
        else:
            self.__nb_roue = nb_roue

    # mon_instance.accelerer(50) ou mon_instance.accelerer()
    def accelerer(self, acceleration = 50):
        print("accélération depuis la voiture")
        if acceleration < 0:
            print("pas d'accélration négative")
            acceleration = 0
        self.vitesse += acceleration

    def deccelerer(self, decceleration = 50):
        self.vitesse -= decceleration

    def klaxoner (self):
        print("Tut tut")

    def __str__(self):
        return f"voiture {self.id} {self.couleur} {self.nb_roue}"

    # result = voiture - other
    def __sub__(self, other:int):
        self.nb_roue -= other
        return self.nb_roue
    def __isub__(self, other):
        pass

print(f"depuis Voiture : {__name__}")
# permet l'éxécution de ce bloc uniquement 
# si ce fichier est le fichier de lancement
# __name__ est un attribut fixé lors du lancement du fichier
#  si ce fichier est lancé, __name__ vaudra __main__
if __name__ == "__main__":
    # instance
    # fstring | interpolation : format de texte à afficher
    voiture_blanche = Voiture(4)
    voiture_blanche.klaxoner()
    print(Voiture.dernier_id, voiture_blanche.dernier_id)
    print(voiture_blanche)
    print(voiture_blanche.accelerer())
    
    voiture_rouge = Voiture(4, 'rouge')
    print(Voiture.dernier_id, voiture_blanche.dernier_id, voiture_rouge.dernier_id)
    print(voiture_rouge)
    print(voiture_rouge - 2)
    print(voiture_rouge)