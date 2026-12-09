"""Lit data/*.xlsx et produit dashboard.html (template.html + données). Usage : python build_dashboard.py"""
import json, pandas as pd
def rows(f, sh): return json.loads(pd.read_excel(f"data/{f}", sheet_name=sh).to_json(orient="records", force_ascii=False))
DATA = {"flux": rows("flux_mensuels.xlsx", "Flux"), "rsrc": rows("recettes_detail.xlsx", "Recettes"), "dpo": rows("depenses_detail.xlsx", "Depenses")}
html = open("template.html", encoding="utf-8").read().replace("/*DATA*/null", json.dumps(DATA, ensure_ascii=False))
open("dashboard.html", "w", encoding="utf-8").write(html); print("dashboard.html généré")
