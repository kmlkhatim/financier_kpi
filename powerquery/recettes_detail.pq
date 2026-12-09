// Excel > Données > Obtenir des données > Requête vide > Éditeur avancé (adapter le chemin)
let
    Source = Excel.Workbook(File.Contents("C:\dashboard_finance\data\recettes_detail.xlsx"), null, true),
    Tbl = Table.PromoteHeaders(Source{[Item="Recettes", Kind="Sheet"]}[Data], [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Tbl, {{"Facture_MAD", type number}})
in
    Types
