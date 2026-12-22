# Gestionnaire de notes pondérées

Projet pédagogique CN3, 2A — dossier préparé pour Elsa Gonzalez avec assistance de ChatGPT.

## Contexte et objectifs

Centraliser des notes sur 20, associer un coefficient à chaque évaluation, calculer une moyenne pondérée et retrouver les notes après fermeture. L'objectif du TP est aussi de pratiquer Git et de documenter l'évolution du programme.

## Fonctionnalités

- Ajouter une note, une matière et un coefficient.
- Vérifier les saisies (note entre 0 et 20, coefficient positif).
- Afficher les notes et calculer la moyenne pondérée.
- Sauvegarder et relire les notes au format JSON.
- Exécuter six tests automatisés.

## Technologies
Python 3, bibliothèque standard (math, json, pathlib, unittest), Git. Aucune dépendance externe.

## Exécution

Depuis le dossier du projet :

```bash
python src/main.py
python -m unittest discover -s tests -v
```

Sous Windows, remplacer éventuellement `python` par `py -3`. Le fichier local notes.json est créé lors du premier ajout et ignoré par Git.

## Calcul
Moyenne = somme(note × coefficient) / somme(coefficients). Exemple : 14 (coef. 2) et 16 (coef. 1) donnent 44/3 = 14,67/20.

## Historique
Le dépôt local contient cinq commits réalisés au fil de la construction assistée du programme. La version finale est identifiée par le tag v1.0.0. L'historique n'est pas présenté comme un travail réalisé antérieurement ou personnellement par Elsa.
