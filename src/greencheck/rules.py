"""Moteur de règles GC-R01 à GC-R05 (ticket GC-02).

À implémenter à partir de docs/rules.md.
Rappels du contrat :
- la date d'analyse est toujours un paramètre : ne jamais lire l'horloge du système ;
- toutes les anomalies d'un produit sont conservées, sans écrasement ;
- chaque anomalie suit le schéma de sortie décrit dans README.md.
"""

RULES = {
    "GC-R01": ("warning", "EXPIRED", "Certification expirée"),
    "GC-R02": ("warning", "INCONSISTENT", "Total de composition hors tolérance"),
    "GC-R03": ("warning", "UNSUBSTANTIATED", "Pourcentage recyclé insuffisamment documenté"),
    "GC-R04": ("warning", "INCOMPLETE", "Justificatif manquant"),
    "GC-R05": ("error", "DATA_ERROR", "Donnée impossible à analyser"),
}


def analyze_product(product, analysis_date):
    """Renvoie la liste des anomalies d'un produit.

    TODO GC-02 : implémenter GC-R01 à GC-R05.
    Pour l'instant, aucun produit n'a d'anomalie.
    """
    return []


def analyze(products, analysis_date):
    """Analyse tous les produits. Statut OK si aucune anomalie, sinon REVIEW."""
    results = []
    for p in products:
        anomalies = analyze_product(p, analysis_date)
        results.append({
            "product_id": p.get("product_id", ""),
            "product_name": p.get("product_name", ""),
            "status": "OK" if not anomalies else "REVIEW",
            "anomalies": anomalies,
        })
    return results
