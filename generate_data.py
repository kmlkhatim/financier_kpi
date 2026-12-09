"""Génère les Excel d'exemple (data/) et les scripts Power Query (powerquery/). Usage : python generate_data.py"""
import numpy as np, pandas as pd
rng = np.random.default_rng(11)
MOIS = [f"2026-{m:02d}" for m in range(1, 11)]; TRI = lambda m: "T" + str((int(m[5:]) - 1) // 3 + 1)
SITES = {"Tétouan": 1.0, "Tanger": 1.5, "Al Hoceima": .6}
SRC = {"Ventes de produits": .55, "Prestations de services": .25, "Abonnements": .15, "Autres produits": .05}
POSTES = {"Salaires": (.34, "Fixe"), "Loyers": (.06, "Fixe"), "Abonnements & logiciels": (.04, "Fixe"), "Achats matières": (.26, "Variable"),
          "Sous-traitance": (.12, "Variable"), "Énergie & transport": (.07, "Variable"), "Marketing": (.05, "Variable"), "Frais divers": (.06, "Variable")}
rs, dp, fl = [], [], []
tre = {s: 2.4e6 * w for s, w in SITES.items()}
for i, m in enumerate(MOIS):
    for s, w in SITES.items():
        R = 1.6e6 * w * (1 + .012 * i) * (1 + .05 * np.sin(i)); T = TRI(m)
        fac = {k: R * p * rng.uniform(.97, 1.03) for k, p in SRC.items()}
        for k, p in SRC.items(): rs.append([m, T, s, k, round(fac[k], 2)])
        F = sum(fac.values()); enc = F * rng.uniform(.9, .99); obj = R * 1.03; n1 = F / (1 + rng.uniform(.04, .12))
        bud0 = 1.6e6 * w * (1 + .012 * i) * .86; fx = vr = bfx = bvr = ach = 0
        for k, (p, nat) in POSTES.items():
            re, bu = bud0 * p * rng.uniform(.95, 1.08), bud0 * p
            dp.append([m, T, s, k, nat, round(re, 2), round(bu, 2)])
            if nat == "Fixe": fx += re; bfx += bu
            else: vr += re; bvr += bu
            if k in ("Achats matières", "Sous-traitance"): ach += re
        dep = fx + vr; tre[s] += enc - dep - (rng.uniform(1e5, 3e5) * w if i in (2, 6) else 0)
        fl.append([m, T, s, round(F, 2), round(enc, 2), round(obj, 2), round(n1, 2), round(fx, 2), round(vr, 2), round(dep, 2), round(bfx, 2), round(bvr, 2), round(bfx + bvr, 2),
                   round(tre[s] * .95, 2), round(tre[s] * .05, 2), round(F * rng.uniform(.9, 1.6), 2), round(ach * rng.uniform(.8, 1.5), 2), round(ach, 2)])
flux = pd.DataFrame(fl, columns=["Mois", "Trimestre", "Site", "Recettes_facturees", "Recettes_encaissees", "Objectif_recettes", "Recettes_N1", "Charges_fixes", "Charges_variables",
    "Depenses_reelles", "Budget_fixes", "Budget_variables", "Budget_depenses", "Banque_fin", "Caisse_fin", "Creances_fin", "Dettes_fin", "Achats"])
rec = pd.DataFrame(rs, columns=["Mois", "Trimestre", "Site", "Source", "Facture_MAD"])
dep = pd.DataFrame(dp, columns=["Mois", "Trimestre", "Site", "Poste", "Nature", "Reel_MAD", "Budget_MAD"])
with pd.ExcelWriter("data/flux_mensuels.xlsx", engine="openpyxl") as w:
    flux.to_excel(w, sheet_name="Flux", index=False)
    ws = w.book.create_sheet("Synthese")   # formules dynamiques (SOMME.SI.ENS en version française d'Excel)
    ws.append(["Mois", "Recettes", "Dépenses", "Solde net", "Marge nette"])
    for r, m in enumerate(MOIS, start=2):
        ws.append([m, f"=SUMIFS(Flux!D:D,Flux!A:A,A{r})", f"=SUMIFS(Flux!J:J,Flux!A:A,A{r})", f"=B{r}-C{r}", f"=D{r}/B{r}"])
rec.to_excel("data/recettes_detail.xlsx", sheet_name="Recettes", index=False)
dep.to_excel("data/depenses_detail.xlsx", sheet_name="Depenses", index=False)
PQ = {"flux": ("flux_mensuels.xlsx", "Flux", ["Recettes_facturees", "Recettes_encaissees", "Objectif_recettes", "Recettes_N1", "Charges_fixes", "Charges_variables", "Depenses_reelles",
        "Budget_fixes", "Budget_variables", "Budget_depenses", "Banque_fin", "Caisse_fin", "Creances_fin", "Dettes_fin", "Achats"],
        [("Solde_net", "[Recettes_facturees] - [Depenses_reelles]"), ("Marge_nette", "([Recettes_facturees] - [Depenses_reelles]) / [Recettes_facturees]"),
         ("Tresorerie_nette", "[Banque_fin] + [Caisse_fin]"), ("Ecart_budget", "([Depenses_reelles] / [Budget_depenses]) - 1"),
         ("DSO_jours", "[Creances_fin] / [Recettes_facturees] * 30"), ("DPO_jours", "[Dettes_fin] / [Achats] * 30")]),
      "recettes_detail": ("recettes_detail.xlsx", "Recettes", ["Facture_MAD"], []),
      "depenses_detail": ("depenses_detail.xlsx", "Depenses", ["Reel_MAD", "Budget_MAD"], [("Ecart_budget", "([Reel_MAD] / [Budget_MAD]) - 1"), ("Taux_consommation", "[Reel_MAD] / [Budget_MAD]")])}
for n, (f, sh, nums, extra) in PQ.items():
    ty = ", ".join(f'{{"{c}", type number}}' for c in nums); steps, prev = "", "Types"
    for k, (c, e) in enumerate(extra): steps += f',\n    Calc{k} = Table.AddColumn({prev}, "{c}", each {e}, type number)'; prev = f"Calc{k}"
    open(f"powerquery/{n}.pq", "w", encoding="utf-8").write(
        f'// Excel > Données > Obtenir des données > Requête vide > Éditeur avancé (adapter le chemin)\nlet\n'
        f'    Source = Excel.Workbook(File.Contents("C:\\dashboard_finance\\data\\{f}"), null, true),\n'
        f'    Tbl = Table.PromoteHeaders(Source{{[Item="{sh}", Kind="Sheet"]}}[Data], [PromoteAllScalars=true]),\n'
        f'    Types = Table.TransformColumnTypes(Tbl, {{{ty}}}){steps}\nin\n    {prev}\n')
print("Excel + Power Query générés")
