"""Oracle : les résultats attendus sur le jeu de référence (data/expected.csv)."""
import csv
import os
import unittest
from datetime import date

from _path import ROOT
from greencheck.loader import load_products
from greencheck.rules import analyze

ANALYSIS_DATE = date(2026, 12, 8)


class OracleTest(unittest.TestCase):
    def test_reference_dataset_matches_expected(self):
        products = load_products(os.path.join(ROOT, "data", "sample.csv"))
        results = {r["product_id"]: r for r in analyze(products, ANALYSIS_DATE)}
        with open(os.path.join(ROOT, "data", "expected.csv"), newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                with self.subTest(product=row["product_id"]):
                    r = results[row["product_id"]]
                    self.assertEqual(r["status"], row["status"])
                    codes = sorted(a["rule_code"] for a in r["anomalies"])
                    expected = sorted(c for c in row["rule_codes"].split(";") if c)
                    self.assertEqual(codes, expected)


if __name__ == "__main__":
    unittest.main()
