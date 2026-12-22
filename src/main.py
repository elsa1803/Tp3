"""Gestionnaire de notes : application console."""
import math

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
        notes.append(lire_nombre("Note : ", 0, 20))
    if notes:
        print(f"Moyenne : {sum(notes)/len(notes):.2f}/20")
    else:
        print("Aucune note.")

if __name__ == "__main__":
    main()
