"""Vérifie que le projet de départ fonctionne avant toute modification."""
import os
import unittest
from datetime import date

from _path import ROOT
from greencheck.loader import load_products
from greencheck.rules import analyze


class SmokeTest(unittest.TestCase):
    def test_reference_dataset_loads(self):
        products = load_products(os.path.join(ROOT, "data", "sample.csv"))
        self.assertEqual(len(products), 8)
        self.assertEqual(products[0]["product_id"], "ECO-GRD-0001")

    def test_analyze_keeps_every_product(self):
        products = load_products(os.path.join(ROOT, "data", "sample.csv"))
        results = analyze(products, date(2026, 12, 8))
        self.assertEqual([r["product_id"] for r in results], [p["product_id"] for p in products])


if __name__ == "__main__":
    unittest.main()
