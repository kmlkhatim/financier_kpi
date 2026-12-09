// Excel > Données > Obtenir des données > Requête vide > Éditeur avancé (adapter le chemin)
let
    Source = Excel.Workbook(File.Contents("C:\dashboard_finance\data\flux_mensuels.xlsx"), null, true),
    Tbl = Table.PromoteHeaders(Source{[Item="Flux", Kind="Sheet"]}[Data], [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Tbl, {{"Recettes_facturees", type number}, {"Recettes_encaissees", type number}, {"Objectif_recettes", type number}, {"Recettes_N1", type number}, {"Charges_fixes", type number}, {"Charges_variables", type number}, {"Depenses_reelles", type number}, {"Budget_fixes", type number}, {"Budget_variables", type number}, {"Budget_depenses", type number}, {"Banque_fin", type number}, {"Caisse_fin", type number}, {"Creances_fin", type number}, {"Dettes_fin", type number}, {"Achats", type number}}),
    Calc0 = Table.AddColumn(Types, "Solde_net", each [Recettes_facturees] - [Depenses_reelles], type number),
    Calc1 = Table.AddColumn(Calc0, "Marge_nette", each ([Recettes_facturees] - [Depenses_reelles]) / [Recettes_facturees], type number),
    Calc2 = Table.AddColumn(Calc1, "Tresorerie_nette", each [Banque_fin] + [Caisse_fin], type number),
    Calc3 = Table.AddColumn(Calc2, "Ecart_budget", each ([Depenses_reelles] / [Budget_depenses]) - 1, type number),
    Calc4 = Table.AddColumn(Calc3, "DSO_jours", each [Creances_fin] / [Recettes_facturees] * 30, type number),
    Calc5 = Table.AddColumn(Calc4, "DPO_jours", each [Dettes_fin] / [Achats] * 30, type number)
in
    Calc5
