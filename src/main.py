"""Gestionnaire de notes : application console."""
import math
from notes import ajouter, moyenne

def lire_nombre(message, minimum, maximum):
    """Demande un nombre fini dans l'intervalle autorisé."""
    while True:
        try:
            valeur = float(input(message).replace(",", "."))
            if math.isfinite(valeur) and minimum <= valeur <= maximum:
                return valeur
        except ValueError:
            pass
        print(f"Valeur attendue entre {minimum} et {maximum}.")

def main():
    print("Calcul de moyenne - notes sur 20")
    notes = []
    while input("Ajouter une note ? (o/n) : ").lower() == "o":
        matiere = input("Matière : ")
        note = lire_nombre("Note : ", 0, 20)
        coefficient = lire_nombre("Coefficient : ", 0.01, 100)
        try:
            ajouter(notes, matiere, note, coefficient)
        except ValueError as erreur:
            print(erreur)
    if notes:
        print(f"Moyenne : {moyenne(notes):.2f}/20")
    else:
        print("Aucune note.")

if __name__ == "__main__":
    main()
