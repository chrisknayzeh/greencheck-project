"""Restitution : export CSV (ticket GC-04) et page HTML (ticket GC-03).

render_html fournit une première page qui affiche la table : à améliorer avec GC-03.
"""
import csv
import html

EXPORT_COLUMNS = ["product_id", "product_name", "status", "rule_code", "message"]


def export_csv(results, path):
    """TODO GC-04 : écrire le rapport CSV.

    Colonnes : product_id, product_name, status, rule_code, message.
    Une ligne par anomalie ; un produit sans anomalie a une ligne avec un code vide.
    """
    raise NotImplementedError("Export CSV à implémenter (ticket GC-04)")


def render_html(results, path, analysis_date):
    total = len(results)
    ok = sum(1 for r in results if r["status"] == "OK")
    rows = []
    for r in results:
        codes = ", ".join(a["rule_code"] for a in r["anomalies"]) or "—"
        details = "<br>".join(html.escape(a["message"]) for a in r["anomalies"]) or "Aucune anomalie"
        label = "Sans anomalie" if r["status"] == "OK" else "À vérifier"
        rows.append(
            f"<tr><td>{html.escape(r['product_id'])}</td><td>{html.escape(r['product_name'])}</td>"
            f"<td><span class='s {r['status'].lower()}'>{label}</span></td><td>{codes}</td><td>{details}</td></tr>"
        )
    page = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><title>GreenCheck · rapport</title>
<style>
body{{font-family:Inter,Arial,sans-serif;color:#2c2e2a;margin:40px;max-width:1100px}}
.kpis{{display:flex;gap:16px;margin:24px 0}} .k{{background:#f5f1e4;border-radius:16px;padding:16px 24px}}
.k b{{display:block;font-size:40px}} table{{border-collapse:collapse;width:100%}}
th{{background:#2c2e2a;color:#fff;text-align:left;padding:10px}} td{{padding:10px;border-bottom:1px solid #e0dbce;vertical-align:top}}
.s{{padding:2px 10px;border-radius:999px;font-weight:600}} .ok{{background:#e4f4d8;color:#356d1c}} .review{{background:#ffe2dd;color:#b83a26}}
</style></head><body>
<h1>GreenCheck · rapport d'analyse</h1><p>Date d'analyse : {analysis_date.isoformat()}</p>
<div class="kpis"><div class="k"><b>{total}</b>analysés</div><div class="k"><b>{ok}</b>sans anomalie</div><div class="k"><b>{total - ok}</b>à vérifier</div></div>
<table><thead><tr><th>Identifiant</th><th>Produit</th><th>Statut</th><th>Règle(s)</th><th>Détail</th></tr></thead>
<tbody>{''.join(rows)}</tbody></table></body></html>"""
    with open(path, "w", encoding="utf-8") as f:
        f.write(page)
