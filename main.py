from voiture import Voiture

voiture_bleue = Voiture(4,'bleu')

print(f"voiture {voiture_bleue.id} {voiture_bleue.couleur} {voiture_bleue.nb_roue}")
print(voiture_bleue.klaxoner)

print(voiture_bleue.vitesse)
voiture_bleue.accelerer()
print(voiture_bleue.vitesse)

print(f"depuis main : {__name__}")

try:
    nombre1 = int(input("Donnez moi un nombre: "))
    print(nombre1 / 0)
except ZeroDivisionError as error:
    print(f"Pas de division par zero: {error}")
except ValueError as error:
    print("Ceci n'est pas un nombre")
except Exception as exception:
    print("Une erreur s'est produite")
finally:
    print("Opération après le try et/ou le except")


print("Mes autres actions")
