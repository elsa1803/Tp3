"""Gestionnaire de notes : application console."""
import math
from notes import ajouter, moyenne
from stockage import charger, sauvegarder
from pathlib import Path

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
    chemin = Path(__file__).resolve().parent.parent / "notes.json"
    try:
        notes = charger(chemin)
    except (OSError, ValueError, TypeError, KeyError) as erreur:
        print(f"Fichier illisible : {erreur}. Aucune modification effectuée.")
        return
    while True:
        print("\n1. Ajouter  2. Afficher  3. Moyenne  4. Quitter")
        choix = input("Choix : ").strip()
        if choix == "1":
            matiere = input("Matière : ")
            note = lire_nombre("Note : ", 0, 20)
            coefficient = lire_nombre("Coefficient : ", 0.01, 100)
            try:
                ajouter(notes, matiere, note, coefficient)
                try:
                    sauvegarder(chemin, notes)
                except OSError:
                    notes.pop()
                    raise
                print("Note enregistrée.")
            except (ValueError, OSError) as erreur:
                print(f"Erreur : {erreur}")
        elif choix == "2":
            if not notes:
                print("Aucune note.")
            for n in notes:
                print(f"{n['matiere']} : {n['note']:.2f}/20 (coef. {n['coefficient']:g})")
        elif choix == "3":
            resultat = moyenne(notes)
            print("Aucune note." if resultat is None else f"Moyenne : {resultat:.2f}/20")
        elif choix == "4":
            break
        else:
            print("Choix invalide.")

if __name__ == "__main__":
    main()
