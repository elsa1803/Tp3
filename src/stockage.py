"""Sauvegarde JSON des notes."""
import json
from pathlib import Path
from notes import ajouter

def charger(chemin):
    chemin = Path(chemin)
    if not chemin.exists():
        return []
    donnees = json.loads(chemin.read_text(encoding="utf-8"))
    if not isinstance(donnees, list):
        raise ValueError("Le fichier doit contenir une liste.")
    notes = []
    for n in donnees:
        ajouter(notes, n["matiere"], n["note"], n["coefficient"])
    return notes

def sauvegarder(chemin, notes):
    chemin = Path(chemin)
    temporaire = chemin.with_suffix(chemin.suffix + ".tmp")
    temporaire.write_text(json.dumps(notes, ensure_ascii=False, indent=2), encoding="utf-8")
    temporaire.replace(chemin)
