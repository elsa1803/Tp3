import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from notes import ajouter, moyenne
from stockage import charger, sauvegarder

class TestNotes(unittest.TestCase):
    def test_moyenne_ponderee(self):
        notes = []
        ajouter(notes, "Maths", 14, 2)
        ajouter(notes, "Java", 16, 1)
        self.assertAlmostEqual(moyenne(notes), 44/3)

    def test_liste_vide(self):
        self.assertIsNone(moyenne([]))

    def test_note_invalide(self):
        for valeur in (-1, 21, float("nan")):
            with self.assertRaises(ValueError):
                ajouter([], "Maths", valeur, 1)

    def test_coefficient_invalide(self):
        with self.assertRaises(ValueError):
            ajouter([], "Maths", 12, 0)

    def test_matiere_vide(self):
        with self.assertRaises(ValueError):
            ajouter([], " ", 12, 1)

    def test_sauvegarde(self):
        with TemporaryDirectory() as dossier:
            chemin = Path(dossier) / "notes.json"
            self.assertEqual(charger(chemin), [])
            notes = []
            ajouter(notes, "Mécanique", 15, 2)
            sauvegarder(chemin, notes)
            self.assertEqual(charger(chemin), notes)

if __name__ == "__main__":
    unittest.main()
