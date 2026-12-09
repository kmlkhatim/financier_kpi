DOSSIER DASHBOARD RECETTES / DÉPENSES (fond bleu)
data/          flux_mensuels.xlsx (onglet Flux + onglet Synthese avec formules SOMME.SI.ENS), recettes_detail.xlsx, depenses_detail.xlsx - données fictives
powerquery/    Scripts M (.pq) : Excel > Requête vide > Éditeur avancé (adapter le chemin)
dashboard.html + charts.js (graphiques) + vendor/chart.umd.js (Chart.js local, fonctionne hors ligne) : garder les 3 ensemble
generate_data.py / build_dashboard.py / template.html
Mise à jour : remplacer les Excel (mêmes colonnes) puis  python build_dashboard.py  (pip install pandas openpyxl)
