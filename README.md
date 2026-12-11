# GreenCheck V1

Mini-produit qui contrôle les déclarations environnementales d'un fichier de produits, signale les anomalies, explique la règle déclenchée et exporte un rapport pour l'équipe RSE.

Projet pédagogique · MSc Data Management · Project Management with GenAI. Toutes les données sont fictives.

## Installer

Python 3.10 ou plus récent. Aucune dépendance externe : uniquement la bibliothèque standard.

```bash
python --version
```

## Lancer

```bash
python run.py data/sample.csv --date 2026-12-08
```

La date d'analyse est **toujours** passée en paramètre : le programme ne lit jamais l'horloge du système. Le rapport est écrit dans `output/report.html` (à ouvrir dans un navigateur) et `output/report.csv`.

## Tester

```bash
python -m unittest discover -s tests -v
```

`tests/test_oracle.py` compare les résultats au jeu de référence `data/expected.csv` (l'oracle).

## Contrat d'entrée

| Champ | Type | Contrainte |
|---|---|---|
| `product_id` | texte (SKU) | obligatoire, unique ; format `ECO-XXX-0000` (catégorie en 3 lettres, numéro sur 4 chiffres) |
| `product_name` | texte | obligatoire |
| `certification` | texte | vide autorisé |
| `cert_expiry` | date ISO | AAAA-MM-JJ ou vide |
| `composition_total_pct` | nombre | 0 à 110 ; cible 100 ± 0,5 |
| `recycled_claim_pct` | nombre | 0 à 100 |
| `recycled_documented_pct` | nombre | 0 à 100 ; vide si absent |
| `evidence_url` | texte | chemin fictif ou vide |

## Schéma de sortie (une anomalie)

```json
{
  "product_id": "ECO-CRN-0004",
  "rule_code": "GC-R03",
  "severity": "warning",
  "status": "UNSUBSTANTIATED",
  "message": "Pourcentage recyclé insuffisamment documenté",
  "observed_value": 80,
  "expected_value": 60,
  "analysis_date": "2026-12-08"
}
```

Invariants : un produit garde toujours son `product_id`, de l'entrée à l'export ; chaque statut non OK est relié à au moins un code de règle.

## Export CSV

Colonnes : `product_id, product_name, status, rule_code, message`. Une ligne par anomalie ; un produit sans anomalie a une ligne avec un code vide.

## Limites connues (projet de départ)

- Les règles GC-R01 à GC-R05 ne sont pas encore implémentées (ticket GC-02) : tous les produits ressortent OK.
- La vérification des colonnes (GC-01) et l'export CSV (GC-04) sont à faire.
- `tests/test_oracle.py` échoue tant que GC-02 n'est pas terminé : c'est normal.
- Pas d'interface d'import : le fichier est passé en ligne de commande.

## Le jeu complet : `data/products_1000.csv`

`data/sample.csv` (8 produits) sert à construire et tester les règles. `data/products_1000.csv` est l'export réel que l'équipe RSE vous transmet : 1 000 lignes, brutes, **à nettoyer avant analyse**.

Il contient les 8 colonnes du contrat d'entrée, plus 4 colonnes de contexte :

| Champ | Contenu |
|---|---|
| `category` | famille de produits |
| `supplier` | fournisseur |
| `claim_text` | allégation environnementale affichée sur la fiche, en texte libre |
| `updated_at` | date de dernière mise à jour de la fiche |

Avant de lancer le moteur :

1. Parcourez le fichier et listez les problèmes de qualité que vous repérez (formats, doublons, valeurs manquantes…).
2. Écrivez un script de nettoyage qui produit `data/products_clean.csv`, avec une règle documentée pour chaque correction.
3. Une fois les règles écrites (GC-02), lancez l'analyse sur le fichier brut puis sur le fichier nettoyé, et comparez les résumés.

Règle d'or : le nettoyage corrige une écriture, il n'invente jamais une valeur. Une donnée impossible à interpréter reste une anomalie GC-R05.
