"""Lecture du fichier de produits (ticket GC-01)."""
import csv

REQUIRED_COLUMNS = [
    "product_id",
    "product_name",
    "certification",
    "cert_expiry",
    "composition_total_pct",
    "recycled_claim_pct",
    "recycled_documented_pct",
    "evidence_url",
]


class SchemaError(Exception):
    """Le fichier ne respecte pas le contrat d'entrée."""


def load_products(path):
    """Lit le CSV et renvoie une liste de dictionnaires (valeurs en texte).

    TODO GC-01 : vérifier que toutes les colonnes de REQUIRED_COLUMNS sont présentes
    et lever SchemaError avec un message explicite si l'une d'elles manque.
    """
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return [{k: (v or "").strip() for k, v in row.items()} for row in reader]
