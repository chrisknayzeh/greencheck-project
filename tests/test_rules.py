"""Cas de test des règles (à compléter par le ou la Quality lead).

Écrivez l'attendu métier à la main, à partir de docs/rules.md, jamais à partir du code généré.
Objectif minimum : 8 tests, dont 2 limites et 2 erreurs (voir l'oracle T01 à T08 dans les consignes).
"""
import unittest
from datetime import date

from _path import ROOT  # noqa: F401
from greencheck.rules import analyze_product

D = date(2026, 12, 8)
BASE = {
    "product_id": "ECO-TST-0000", "product_name": "Produit test", "certification": "GOTS",
    "cert_expiry": "2027-06-30", "composition_total_pct": "100",
    "recycled_claim_pct": "50", "recycled_documented_pct": "50", "evidence_url": "docs/ECO-TST-0000.pdf",
}


def codes(**changes):
    p = dict(BASE, **changes)
    return sorted(a["rule_code"] for a in analyze_product(p, D))


class RulesTest(unittest.TestCase):
    def test_nominal_ok(self):
        self.assertEqual(codes(), [])

    def test_t01_expired_certification(self):
        self.assertEqual(codes(cert_expiry="2026-09-30"), ["GC-R01"])

    # TODO T02 : composition = 99.5 -> aucune anomalie (limite incluse)
    # TODO T03 : composition = 99.49 -> GC-R02
    # TODO T04 : allégué 80, documenté 60 -> GC-R03
    # TODO T05 : preuve vide -> GC-R04, pas de GC-R03
    # TODO T06 : cert_expiry = "31/02/2027" -> GC-R05, sans exception
    # TODO T07 : colonne product_id absente -> import refusé avec un message (loader)
    # TODO T08 : produit qui déclenche R01 et R04 -> 2 anomalies conservées


if __name__ == "__main__":
    unittest.main()
