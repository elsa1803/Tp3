"""Gestionnaire de notes : application console."""
def main():
    print("Calcul de moyenne - notes sur 20")
    notes = []
    while True:
        saisie = input("Note (ou fin) : ")
        if saisie.lower() == "fin":
            break
        notes.append(float(saisie))
    if notes:
        print(f"Moyenne : {sum(notes)/len(notes):.2f}/20")
    else:
        print("Aucune note.")

if __name__ == "__main__":
    main()
