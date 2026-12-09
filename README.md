# Tableau de Bord Financier & Contrôle de Gestion (MAD)

Application de pilotage financier et budgétaire conçue pour consolider, transformer et visualiser les données de recettes, dépenses, trésorerie et délais de paiement (exercice 2026, en **MAD**)[cite: 1, 2]. Le projet combine **Excel / Power Query**, **Python** et une interface web interactive basée sur **HTML / Chart.js** afin d'offrir une lecture claire des indicateurs clés et des écarts de gestion[cite: 1].

![Vue globale Recettes et Dépenses](https://github.com/kmlkhatim/financier_kpi/blob/main/captures/Tableau%20de%20bord%20Recettes%20%3A%20De%CC%81penses.png)

---

## 🎯 Objectifs & Périmètre Métier

Ce tableau de bord répond aux besoins de suivi financier et opérationnel d'une structure multi-sites :

* **Pilotage de la performance financière :** suivi des recettes totales, dépenses totales, solde net, marge nette et trésorerie nette disponible
* **Maîtrise budgétaire :** analyse des écarts réel vs budget prévisionnel, répartition des charges fixes et variables, et consommation par poste (Salaires, Achats matières, Sous-traitance, Énergie & transport, Loyers, Frais divers, Marketing, Abonnements & logiciels)
* **Gestion du besoin en fonds de roulement & trésorerie :** suivi du DSO (délai d'encaissement clients), du DPO (délai de règlement fournisseurs), du taux d'encaissement, des créances vs dettes et de la trésorerie par site (Tanger, Tétouan, Al Hoceïma)
* **Filtrage dynamique :** navigation multi-vues avec filtres interactifs (*Période*, *Site*, *Charges*)[cite: 1, 2, 3, 4, 5, 6]

---

## 🏗️ Architecture & Pipeline de Données

Le projet suit une chaîne de traitement structurée de la donnée brute jusqu'au rendu interactif :

1. **Sources de données (`data/`) :** classeurs Excel d'entrée (`flux_mensuels.xlsx`, `recettes_detail.xlsx`, `depenses_detail.xlsx`)[cite: 1]
2. **Préparation & transformation (`powerquery/`) :** requêtes Power Query (`flux.pq`, `recettes_detail.pq`, `depenses_detail.pq`) pour nettoyer, structurer et normaliser les tables[cite: 1]
3. **Automatisation & génération Python :**
   * `generate_data.py` : génération / préparation des jeux de données[cite: 1]
   * `build_dashboard.py` : assemblage et génération du tableau de bord HTML à partir du modèle (`template.html`) et des données[cite: 1]
   * `graphiques.py` : génération des visualisations statiques et animées dans `graphiques/` (`animation.gif`, `0_panneau_complet.png`, etc.)[cite: 1]
4. **Interface interactive (`dashboard.html`, `charts.js`, `vendor/chart.umd.js`) :** rendu web interactif des graphiques et indicateurs[cite: 1]

---

## 🖥️ Aperçu des 5 Vues du Tableau de Bord

### 1. Cartes KPI
Vue synthétique regroupant les 10 indicateurs clés (Recettes totales `52,89 M MAD`, Dépenses totales `45,51 M MAD`, Solde net `7,38 M MAD`, Marge nette `14,0 %`, Trésorerie nette disponible `10,68 M MAD`, Écart budgétaire `1,2 %`, DSO `37 j`, DPO `32 j`, Part des charges fixes `44,3 %` et Taux d'encaissement `94,3 %`) avec statut par rapport aux objectifs[cite: 2].

![Cartes KPI](https://github.com/kmlkhatim/financier_kpi/blob/main/captures/cartes%20KPI.png)

### 2. Tableau de Bord Recettes / Dépenses
Vision consolidée associant les KPI principaux, l'évolution mensuelle des recettes, dépenses et solde net, la courbe de trésorerie nette, la répartition des dépenses par poste et le tableau *Réel vs budget*[cite: 5].

![Tableau de bord Recettes et Dépenses](https://github.com/kmlkhatim/financier_kpi/blob/main/captures/Tableau%20de%20bord%20Recettes%20%3A%20De%CC%81penses.png)

### 3. Recettes
Analyse détaillée du chiffre d'affaires et de l'encaissement : recettes vs objectif et N-1, facturé vs encaissé, répartition par source (*Abonnements*, *Autres produits*, *Prestations de services*, *Ventes de produits*) et comparaison par site (*Al Hoceïma*, *Tanger*, *Tétouan*)[cite: 4].

![Recettes](https://github.com/kmlkhatim/financier_kpi/blob/main/captures/Recettes.png)

### 4. Dépenses & Budget
Suivi des charges et du budget : dépenses vs budget mensuel, répartition charges fixes vs variables, graphique en anneau des dépenses par poste et suivi détaillé des écarts et taux de consommation[cite: 3].

![Dépenses et budget](https://github.com/kmlkhatim/financier_kpi/blob/main/captures/De%CC%81penses%20%26%20budget.png)

### 5. Trésorerie & Délais de Paiement
Pilotage de la liquidité et des délais de règlement : trésorerie nette disponible, DSO vs objectif, DPO, taux d'encaissement, suivi temporel DSO/DPO, créances clients vs dettes fournisseurs et trésorerie par site[cite: 6].

![Trésorerie et délais de paiement](https://github.com/kmlkhatim/financier_kpi/blob/main/captures/Tre%CC%81sorerie%20%26%20de%CC%81lais%20de%20paiement.png)

---

## 📁 Organisation du Dépôt

```text
dashboard_finance/
├── data/                  # Fichiers sources Excel (.xlsx)
├── powerquery/            # Scripts de transformation Power Query (.pq)
├── captures/              # Captures d'écran des vues du tableau de bord (.jpg)
├── graphiques/            # Visuels générés par Python (.png, animation.gif)
├── vendor/                # Librairie locale Chart.js (chart.umd.js)
├── generate_data.py       # Script Python de préparation des données
├── build_dashboard.py     # Script Python de construction de dashboard.html
├── graphiques.py          # Script Python de génération des graphiques
├── template.html          # Gabarit HTML du tableau de bord
├── charts.js              # Logique d'affichage et d'interaction des graphiques
├── dashboard.html         # Tableau de bord HTML prêt à être ouvert
└── README.txt             # Notes initiales du projet
```[cite: 1]

---

## 🚀 Utilisation Rapide

### Consulter le tableau de bord directement
Ouvrez simplement le fichier `dashboard.html` dans votre navigateur web[cite: 1].

### Régénérer les données, graphiques et le tableau de bord (Python)
Depuis le dossier `dashboard_finance/` :

```bash
python3 generate_data.py
python3 graphiques.py
python3 build_dashboard.py
