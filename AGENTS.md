# Consignes pour l'agent (GitHub Copilot)

## Le projet
GreenCheck V1 : contrôle de déclarations environnementales sur un fichier CSV. Lis `README.md` et `docs/rules.md` avant toute modification.

## Commandes
- Lancer : `python run.py data/sample.csv --date 2026-12-08`
- Tester : `python -m unittest discover -s tests -v`

## Règles de travail
- Traite **un seul ticket** à la fois (GC-01 à GC-06, voir `docs/backlog.md`).
- Commence par reformuler le besoin, lister les fichiers à modifier et les tests à ajouter. **Attends la validation** avant d'éditer.
- Respecte le contrat d'entrée et le schéma de sortie décrits dans `README.md`.
- La date d'analyse est un paramètre : n'utilise jamais `date.today()` ni l'horloge du système.
- Conserve toutes les anomalies d'un produit, sans en écraser aucune.
- Termine par : le résumé du diff, les tests lancés et leurs résultats, les limites restantes.

## Interdits
- Ne modifie pas `data/` (jeu de référence et oracle).
- N'ajoute aucune dépendance externe (bibliothèque standard Python uniquement).
- N'écris aucun secret, mot de passe, clé d'API ni donnée personnelle.
- Ne modifie pas un test existant pour le faire passer : corrige le code.
