# SQL Analytique pour le Reporting Métier

> **Produire des KPIs fiables depuis une base de données relationnelle**

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Domaine](https://img.shields.io/badge/Domaine-Data%20Analysis-green)
![Statut](https://img.shields.io/badge/Statut-Portfolio-orange)
![Données](https://img.shields.io/badge/Données-Simulées%2FAnonymisées-lightgrey)

---

## Contexte métier

Le reporting métier est fondamental pour le pilotage opérationnel. Les équipes business ont besoin d'indicateurs fiables, actualisés et explicables produits directement depuis la base de données transactionnelle.

---

## Problème traité

Construire des requêtes SQL analytiques robustes (CTEs, Window Functions, fonctions d'agrégation avancées) pour produire des KPIs métier fiables et des analyses de cohortes.

---

## Solution proposée

Pipeline SQL complet : CTEs pour la lisibilité, RANK/LAG/LEAD pour les comparaisons temporelles, ROLLUP pour les totaux hiérarchiques, requêtes de rétention de cohortes.

---

## Technologies utilisées

| Outil | Usage |
|-------|-------|
| Python 3.10+ | Langage principal |
| pandas / numpy | Manipulation des données |
| scikit-learn | Machine Learning & preprocessing |
| matplotlib / seaborn | Visualisation |
| Jupyter Notebook | Exploration interactive |

> Voir `requirements.txt` pour la liste complète.

---

## Structure du projet

```
sql-analytic-reporting/
├── README.md              ← Ce fichier
├── PORTFOLIO.md           ← Documentation complète du cas d'usage
├── .gitignore
├── requirements.txt
├── notebooks/             ← Jupyter Notebooks d'exploration
├── src/                   ← Code Python modulaire
├── data_sample/           ← Données simulées (anonymisées)
├── figures/               ← Graphiques et visualisations
├── reports/               ← Rapports et synthèses
└── docs/                  ← Documentation complémentaire
```

---

## Installation

```bash
# 1. Cloner le dépôt
git clone https://github.com/TSAGUE25/sql-analytic-reporting.git
cd sql-analytic-reporting

# 2. Créer un environnement virtuel
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate    # Windows

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Lancer Jupyter
jupyter notebook
```

---

## Métriques clés (données simulées)

```
Taux de rétention, CA par région, comparaisons N-1, rang par catégorie
```

---

## Valeur métier

Réduction du temps de reporting de 4h à 20min. Indicateurs fiables et reproductibles.

---

## Limites

SQLite en démo. Pas de connexion BDD production.

---

## Prochaines améliorations

Migration PostgreSQL. Intégration Power BI. Automatisation via dbt.

---

## Avertissement — Confidentialité

> **Toutes les données utilisées dans ce projet sont simulées, synthétiques ou anonymisées.**
> Aucune donnée réelle, confidentielle ou propriétaire n'est présente dans ce dépôt.
> Ce projet est un cas d'usage pédagogique à destination du portfolio professionnel d'Emmanuel TSAGUE.

---

## Contributors

**TSAGUE EMMANUEL** - Data Scientist  
Specialise en Machine Learning, Data Analysis et systemes decisionnels.  
Formation Datascientest 2024 | EDF MAD EDVANCE  
Email : [emmatsague@yahoo.fr](mailto:emmatsague@yahoo.fr)  
LinkedIn : [emmanuel-tsague-114295414](https://www.linkedin.com/in/emmanuel-tsague-114295414)  
GitHub : [github.com/TSAGUE25](https://github.com/TSAGUE25)

