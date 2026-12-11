"""Lancement : python run.py data/sample.csv --date 2026-12-08"""
import argparse
import os
import sys
from datetime import date

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
from greencheck.loader import load_products, SchemaError  # noqa: E402
from greencheck.rules import analyze  # noqa: E402
from greencheck.report import export_csv, render_html  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description="GreenCheck : analyse d'un fichier de produits")
    parser.add_argument("csv_path")
    parser.add_argument("--date", required=True, help="date d'analyse au format AAAA-MM-JJ")
    parser.add_argument("--out", default="output")
    args = parser.parse_args()
    analysis_date = date.fromisoformat(args.date)
    try:
        products = load_products(args.csv_path)
    except SchemaError as e:
        print(f"Import refusé : {e}")
        return 1
    results = analyze(products, analysis_date)
    os.makedirs(args.out, exist_ok=True)
    try:
        export_csv(results, os.path.join(args.out, "report.csv"))
    except NotImplementedError as e:
        print(f"Export CSV non disponible : {e}")
    render_html(results, os.path.join(args.out, "report.html"), analysis_date)
    review = sum(1 for r in results if r["status"] != "OK")
    print(f"{len(results)} produits analysés, {review} à vérifier.")
    print(f"Rapport : {args.out}/report.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
