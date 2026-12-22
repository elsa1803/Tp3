"""Calculs indépendants de l'interface."""
import math

def ajouter(notes, matiere, note, coefficient):
    matiere = matiere.strip()
    if not matiere:
        raise ValueError("Matière obligatoire.")
    if not math.isfinite(note) or not 0 <= note <= 20:
        raise ValueError("Note hors limites.")
    if not math.isfinite(coefficient) or not 0 < coefficient <= 100:
        raise ValueError("Coefficient hors limites.")
    notes.append({"matiere": matiere, "note": note, "coefficient": coefficient})

def moyenne(notes):
    """Retourne la moyenne pondérée, ou None si la liste est vide."""
    if not notes:
        return None
    return sum(n["note"] * n["coefficient"] for n in notes) / sum(
        n["coefficient"] for n in notes
    )
