// Excel > Données > Obtenir des données > Requête vide > Éditeur avancé (adapter le chemin)
let
    Source = Excel.Workbook(File.Contents("C:\dashboard_finance\data\depenses_detail.xlsx"), null, true),
    Tbl = Table.PromoteHeaders(Source{[Item="Depenses", Kind="Sheet"]}[Data], [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Tbl, {{"Reel_MAD", type number}, {"Budget_MAD", type number}}),
    Calc0 = Table.AddColumn(Types, "Ecart_budget", each ([Reel_MAD] / [Budget_MAD]) - 1, type number),
    Calc1 = Table.AddColumn(Calc0, "Taux_consommation", each [Reel_MAD] / [Budget_MAD], type number)
in
    Calc1
