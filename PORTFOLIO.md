# CAS D'USAGE 4 — SQL Analytique pour le Reporting Métier
## Produire des indicateurs métier fiables à partir d'une base de données relationnelle

> **Auteur :** Emmanuel TSAGUE — Data Scientist / Data Analyst  
> **Domaine :** Data Analysis, Business Intelligence, Pilotage par les indicateurs  
> **Repository GitHub :** `sql-analytics-business-reporting`  
> **Statut :** Portfolio — données simulées  
> **Date :** Juin 2026

---

## TABLE DES MATIÈRES

1. Titre et résumé exécutif
2. Contexte métier
3. Pourquoi ce sujet existe dans l'organisation
4. Problème métier formulé comme défi opérationnel
5. Objectifs du projet
6. Données utilisées
7. Préparation des données
8. Méthodes, requêtes et outils
9. Démarche étape par étape
10. Métriques utilisées
11. Résultats attendus (simulés)
12. Valeur métier
13. Limites du projet
14. Améliorations possibles
15. Architecture GitHub recommandée
16. README GitHub complet
17. Version courte pour CV
18. Version orale pour entretien
19. Version portfolio longue
20. Post LinkedIn professionnel
21. Questions d'entretien avec réponses
22. Compétences démontrées
23. Tableau Compétence / Preuve / Valeur / Phrase CV
24. Conseils pour publier sur GitHub

---

## 1. TITRE ET RÉSUMÉ EXÉCUTIF

### Titre complet

**"SQL Analytique pour produire des indicateurs métier fiables à partir d'une base de données — Du SELECT brut au reporting décisionnel"**

### Résumé exécutif

> Un résumé exécutif est un texte court destiné à un décideur pressé : il donne l'essentiel du projet en quelques lignes.

Une organisation dispose de données relationnelles — clients, contrats, ventes, paiements, interventions — réparties dans plusieurs tables. Les équipes métier ont besoin d'indicateurs fiables pour prendre des décisions : chiffre d'affaires, clients actifs, taux de conversion, impayés, performance par région. Ce projet démontre une démarche SQL analytique complète, de la requête simple au pipeline de reporting automatisé, exploitable dans Power BI ou Python.

> **Base de données relationnelle :** système de stockage de données organisées en tables liées entre elles par des clés. Exemple : une table `clients` liée à une table `contrats` via l'identifiant client.

**Résultats hypothétiques (simulés pour portfolio) :**
- 12 indicateurs métier clés calculés et documentés
- Réduction du temps de production du reporting de 4 heures à 15 minutes (estimé)
- Zéro erreur de doublon ou d'incohérence détectée grâce aux contrôles SQL intégrés

---

## 2. CONTEXTE MÉTIER

### Qui est concerné ?

| Organisation | Besoin SQL analytique |
|-------------|----------------------|
| **Entreprise commerciale** | Chiffre d'affaires, taux de conversion, fidélisation |
| **Établissement financier** | Encours, impayés, score client, flux de trésorerie |
| **Exploitant énergie** | Compteurs, consommations, contrats, anomalies |
| **Collectivité** | Interventions, délais, budgets, activité par service |
| **E-commerce** | Commandes, paniers abandonnés, LTV client |
| **Industrie** | Ordres de fabrication, délais, taux de service |

### Contexte opérationnel

Dans la plupart des organisations, les données sont stockées dans des bases de données relationnelles : ERP (progiciel de gestion intégré), CRM (gestion de la relation client), GMAO (gestion de maintenance), systèmes de facturation ou entrepôts de données.

> **ERP (Enterprise Resource Planning) :** logiciel intégré qui centralise la gestion des processus d'une entreprise : achats, ventes, stock, production, RH, finances. SAP, Oracle, Odoo sont des exemples d'ERP.

> **CRM (Customer Relationship Management) :** logiciel de gestion de la relation client. Il centralise les informations sur les clients, les contacts, les opportunités commerciales et les historiques d'interaction. Salesforce, HubSpot, Microsoft Dynamics sont des exemples.

> **GMAO (Gestion de Maintenance Assistée par Ordinateur) :** logiciel qui centralise les opérations de maintenance : bons de travaux, interventions, équipements, historiques de pannes.

Le problème universel est le suivant : les données existent, mais produire un indicateur fiable nécessite de joindre plusieurs tables, filtrer les bons enregistrements, gérer les doublons, traiter les valeurs nulles et agréger correctement. Sans démarche rigoureuse, les chiffres du reporting varient selon qui les calcule et comment.

---

## 3. POURQUOI CE SUJET EXISTE DANS L'ORGANISATION

### La réponse directe

Ce sujet existe parce que **"tout le monde a des données, mais personne n'a les mêmes chiffres"**.

### Les causes concrètes du problème

| Cause | Exemple concret | Conséquence |
|-------|-----------------|-------------|
| **Données dans plusieurs systèmes** | Ventes dans SAP, clients dans Salesforce, paiements dans la banque | Personne ne voit le tableau complet |
| **Requêtes non documentées** | Chaque analyste a son propre Excel avec ses propres filtres | 3 analystes, 3 chiffres différents |
| **Pas de définition commune** | "Client actif" = 3 définitions différentes selon les équipes | Reporting incohérent |
| **Mises à jour manuelles** | Le reporting est refait à la main chaque mois | Erreurs, perte de temps |
| **Absence de contrôles qualité** | Les doublons ne sont pas détectés | Chiffres gonflés |
| **Accès restreint** | Seuls les techniciens savent interroger la base | Les métiers attendent toujours |

---

## 4. PROBLÈME MÉTIER FORMULÉ COMME DÉFI OPÉRATIONNEL

### Le problème principal

> "Notre reporting mensuel prend 3 à 4 heures, les chiffres varient selon qui les calcule, et personne n'est sûr que le chiffre d'affaires affiché est le bon."

### Les défis opérationnels concrets

1. **Défi de la fiabilité** : Comment garantir que le chiffre d'affaires calculé en SQL est identique chaque mois, quel que soit l'analyste ?

2. **Défi de la jointure** : Comment combiner correctement des données clients, contrats et paiements sans créer de doublons ?

3. **Défi de la définition** : Comment définir rigoureusement un "client actif", un "contrat en cours", un "impayé" dans une requête SQL réutilisable ?

4. **Défi de la temporalité** : Comment calculer des évolutions mensuelles, des glissements annuels, des cohortes dans SQL ?

5. **Défi de la performance** : Comment écrire des requêtes efficaces qui ne paralysent pas la base de données ?

6. **Défi de l'automatisation** : Comment passer d'une requête ad hoc à un pipeline de reporting automatisé ?

---

## 5. OBJECTIFS DU PROJET

### Objectif principal

Construire une bibliothèque de requêtes SQL analytiques documentées, testées et réutilisables, permettant de produire des indicateurs métier fiables, traçables et automatisables.

### Objectifs secondaires

| Objectif | Description | Livrable |
|----------|-------------|----------|
| **Structurer** | Organiser les requêtes par thème métier | Dossier `/sql/` structuré |
| **Documenter** | Commenter chaque requête avec sa définition métier | Headers SQL standardisés |
| **Contrôler** | Intégrer des vérifications qualité dans les requêtes | Requêtes de contrôle |
| **Automatiser** | Connecter les requêtes à Power BI ou Python | Pipeline de reporting |
| **Optimiser** | Écrire des requêtes performantes avec index et CTE | Requêtes < 5 secondes |
| **Former** | Produire un guide SQL pédagogique réutilisable | Documentation GitHub |

---

## 6. DONNÉES UTILISÉES

### Schéma de la base de données simulée

> **Schéma de base de données :** plan qui décrit comment les tables sont organisées et comment elles sont liées entre elles.

> **Note :** Le schéma ci-dessous est **entièrement simulé** à titre pédagogique. Il représente une base de données générique applicable à un contexte commercial, énergétique ou de services.

```
┌──────────────┐     ┌──────────────────┐     ┌───────────────────┐
│   clients    │─────│    contrats      │─────│    paiements      │
│  id_client   │     │  id_contrat      │     │  id_paiement      │
│  nom         │     │  id_client  (FK) │     │  id_contrat  (FK) │
│  region      │     │  date_debut      │     │  date_paiement    │
│  segment     │     │  date_fin        │     │  montant          │
│  date_creation│    │  montant_annuel  │     │  statut           │
│  statut      │     │  type_contrat    │     │  mode_paiement    │
└──────────────┘     │  statut          │     └───────────────────┘
                     └──────────────────┘
                              │
                     ┌──────────────────┐
                     │  interventions   │
                     │  id_intervention │
                     │  id_contrat (FK) │
                     │  date_intervention│
                     │  type_action     │
                     │  duree_heures    │
                     │  statut          │
                     └──────────────────┘
```

> **FK (Foreign Key — Clé étrangère) :** colonne dans une table qui fait référence à la clé primaire d'une autre table. Par exemple, `id_client` dans la table `contrats` fait référence à `id_client` dans la table `clients`. C'est ce qui permet de joindre les deux tables.

### Description des tables

**Table `clients`**

| Colonne | Type | Description | Utilité analytique |
|---------|------|-------------|-------------------|
| `id_client` | INTEGER | Identifiant unique du client (PK) | Clé de jointure |
| `nom_client` | TEXT | Nom du client | Identification |
| `region` | TEXT | Région géographique | Analyse géographique |
| `segment` | TEXT | Catégorie : Grand compte, PME, Particulier | Segmentation |
| `date_creation` | DATE | Date d'entrée en relation | Ancienneté, cohortes |
| `statut` | TEXT | Actif / Inactif / Résilié | Filtrage |
| `commercial_ref` | TEXT | Responsable commercial | Performance commerciale |

**Table `contrats`**

| Colonne | Type | Description | Utilité analytique |
|---------|------|-------------|-------------------|
| `id_contrat` | INTEGER | Identifiant unique du contrat (PK) | Clé de jointure |
| `id_client` | INTEGER | Référence client (FK) | Lien avec la table clients |
| `date_debut` | DATE | Date de début du contrat | Durée, cohortes |
| `date_fin` | DATE | Date de fin prévue | Contrats actifs |
| `montant_annuel` | DECIMAL | Valeur annuelle du contrat en € | Chiffre d'affaires |
| `type_contrat` | TEXT | Standard, Premium, Maintenance | Analyse produit |
| `statut` | TEXT | Actif / Résilié / Suspendu | Filtrage |
| `date_resiliation` | DATE | Date effective de résiliation | Churn |

**Table `paiements`**

| Colonne | Type | Description | Utilité analytique |
|---------|------|-------------|-------------------|
| `id_paiement` | INTEGER | Identifiant unique du paiement (PK) | Clé |
| `id_contrat` | INTEGER | Référence contrat (FK) | Lien avec contrats |
| `date_paiement` | DATE | Date du paiement | Analyse temporelle |
| `montant` | DECIMAL | Montant payé en € | Encaissements |
| `statut` | TEXT | Payé / En attente / Impayé | Suivi recouvrement |
| `mode_paiement` | TEXT | Virement, prélèvement, chèque | Analyse mode |
| `date_echeance` | DATE | Date d'échéance prévue | Calcul retard |

**Table `interventions`**

| Colonne | Type | Description | Utilité analytique |
|---------|------|-------------|-------------------|
| `id_intervention` | INTEGER | Identifiant unique (PK) | Clé |
| `id_contrat` | INTEGER | Référence contrat (FK) | Lien avec contrats |
| `date_intervention` | DATE | Date de l'intervention | Analyse temporelle |
| `type_action` | TEXT | Création, Modification, Résiliation, Incident | Catégorisation |
| `duree_heures` | DECIMAL | Durée de l'intervention | Charge de travail |
| `statut` | TEXT | Ouvert / Fermé / En cours | Suivi |
| `agent` | TEXT | Agent ou équipe responsable | Performance équipe |

### Risques qualité des données SQL

| Problème | Symptôme en SQL | Impact | Requête de détection |
|----------|-----------------|--------|----------------------|
| **Doublons** | Même client enregistré deux fois | CA surestimé | `GROUP BY + HAVING COUNT > 1` |
| **Valeurs NULL** | JOIN qui exclut des lignes | Indicateurs sous-estimés | `WHERE col IS NULL` |
| **Jointure multiplicative** | Une table avec N lignes jointe à M lignes → N×M lignes | CA multiplié artificiellement | Vérifier le nombre de lignes avant/après JOIN |
| **Filtre manquant** | Contrats résiliés inclus dans le CA actif | CA surestimé | Toujours filtrer sur `statut = 'Actif'` |
| **Dates incohérentes** | date_fin < date_debut | Durée négative | `WHERE date_fin < date_debut` |
| **Montants négatifs** | Avoirs, remboursements | CA net différent du brut | `WHERE montant < 0` |
| **Orphelins** | Contrats sans client (FK manquante) | Lignes perdues dans les JOINs | `LEFT JOIN + WHERE id IS NULL` |

> **Jointure multiplicative (cartesian product) :** erreur fréquente en SQL où une jointure mal formulée multiplie les lignes. Par exemple, si un client a 3 contrats et que la jointure est mal écrite, chaque ligne client peut être répétée 3 fois, gonflant artificiellement tous les totaux.

---

## 7. PRÉPARATION DES DONNÉES

### Création de la base simulée (SQLite)

```python
import sqlite3
import pandas as pd
import numpy as np
from datetime import date, timedelta
import random

# Création de la base SQLite locale
conn = sqlite3.connect("data_sample/business_analytics.db")
cursor = conn.cursor()

# ─── Table clients ───
cursor.execute("""
CREATE TABLE IF NOT EXISTS clients (
    id_client       INTEGER PRIMARY KEY,
    nom_client      TEXT NOT NULL,
    region          TEXT,
    segment         TEXT,
    date_creation   DATE,
    statut          TEXT DEFAULT 'Actif',
    commercial_ref  TEXT
)
""")

# ─── Table contrats ───
cursor.execute("""
CREATE TABLE IF NOT EXISTS contrats (
    id_contrat      INTEGER PRIMARY KEY,
    id_client       INTEGER REFERENCES clients(id_client),
    date_debut      DATE,
    date_fin        DATE,
    montant_annuel  DECIMAL(12,2),
    type_contrat    TEXT,
    statut          TEXT DEFAULT 'Actif',
    date_resiliation DATE
)
""")

# ─── Table paiements ───
cursor.execute("""
CREATE TABLE IF NOT EXISTS paiements (
    id_paiement     INTEGER PRIMARY KEY,
    id_contrat      INTEGER REFERENCES contrats(id_contrat),
    date_paiement   DATE,
    montant         DECIMAL(12,2),
    statut          TEXT,
    mode_paiement   TEXT,
    date_echeance   DATE
)
""")

# ─── Table interventions ───
cursor.execute("""
CREATE TABLE IF NOT EXISTS interventions (
    id_intervention INTEGER PRIMARY KEY,
    id_contrat      INTEGER REFERENCES contrats(id_contrat),
    date_intervention DATE,
    type_action     TEXT,
    duree_heures    DECIMAL(5,2),
    statut          TEXT,
    agent           TEXT
)
""")

conn.commit()
print("Base de données créée avec succès.")
```

### Insertion de données simulées

```python
import random
from datetime import date, timedelta

random.seed(42)

regions = ["Île-de-France", "PACA", "Auvergne-Rhône-Alpes", "Occitanie", "Bretagne"]
segments = ["Grand compte", "PME", "Particulier"]
commerciaux = ["Dupont", "Martin", "Leroy", "Bernard", "Moreau"]
types_contrats = ["Standard", "Premium", "Maintenance"]
modes_paiement = ["Virement", "Prélèvement", "Chèque"]
types_action = ["Création", "Modification", "Résiliation", "Incident", "Renouvellement"]

# Génération de 500 clients simulés
clients_data = []
for i in range(1, 501):
    date_creation = date(2020, 1, 1) + timedelta(days=random.randint(0, 1800))
    statut = random.choices(["Actif", "Inactif", "Résilié"], weights=[70, 15, 15])[0]
    clients_data.append((
        i, f"Client_{i:04d}", random.choice(regions),
        random.choice(segments), date_creation, statut,
        random.choice(commerciaux)
    ))

cursor.executemany(
    "INSERT INTO clients VALUES (?,?,?,?,?,?,?)", clients_data
)

# Génération de 800 contrats simulés
contrats_data = []
for i in range(1, 801):
    id_client = random.randint(1, 500)
    date_debut = date(2021, 1, 1) + timedelta(days=random.randint(0, 1460))
    duree = random.randint(12, 48)
    date_fin = date_debut + timedelta(days=duree * 30)
    montant = round(random.uniform(1000, 50000), 2)
    statut = random.choices(["Actif", "Résilié", "Suspendu"], weights=[65, 25, 10])[0]
    date_resiliation = (date_debut + timedelta(days=random.randint(90, duree * 30))) \
        if statut == "Résilié" else None
    contrats_data.append((
        i, id_client, date_debut, date_fin, montant,
        random.choice(types_contrats), statut, date_resiliation
    ))

cursor.executemany(
    "INSERT INTO contrats VALUES (?,?,?,?,?,?,?,?)", contrats_data
)

conn.commit()
print("Données simulées insérées.")
```

### Connexion Python → SQL pour l'analyse

```python
# Exécuter une requête SQL depuis Python
def run_query(sql, conn):
    return pd.read_sql_query(sql, conn)

# Test de connexion
df_test = run_query("SELECT COUNT(*) as nb_clients FROM clients", conn)
print(df_test)
```

---

## 8. MÉTHODES, REQUÊTES ET OUTILS

### A. Les fondamentaux — SELECT, WHERE, GROUP BY

> **SELECT :** instruction SQL qui choisit les colonnes à afficher. C'est la base de toute requête.

> **WHERE :** filtre les lignes selon une condition. Équivalent du filtre dans Excel.

> **GROUP BY :** regroupe les lignes ayant la même valeur dans une colonne pour calculer des agrégats (somme, moyenne, compte).

> **HAVING :** comme WHERE, mais appliqué APRÈS le GROUP BY, sur les résultats agrégés.

```sql
-- ─────────────────────────────────────────────────────────
-- REQUÊTE 01 : Nombre de clients par région et par segment
-- Objectif : comprendre la répartition du portefeuille
-- ─────────────────────────────────────────────────────────
SELECT
    region,
    segment,
    COUNT(id_client)    AS nb_clients,
    SUM(CASE WHEN statut = 'Actif' THEN 1 ELSE 0 END) AS nb_actifs
FROM clients
GROUP BY region, segment
ORDER BY nb_clients DESC;
```

```sql
-- ─────────────────────────────────────────────────────────
-- REQUÊTE 02 : Régions avec plus de 20 clients actifs
-- Objectif : identifier les marchés principaux
-- ─────────────────────────────────────────────────────────
SELECT
    region,
    COUNT(id_client) AS nb_clients_actifs
FROM clients
WHERE statut = 'Actif'
GROUP BY region
HAVING COUNT(id_client) > 20
ORDER BY nb_clients_actifs DESC;
```

### B. JOIN — Combiner plusieurs tables

> **JOIN (Jointure) :** opération qui combine des lignes de deux tables en les reliant par une colonne commune (clé).

> **INNER JOIN :** retourne uniquement les lignes qui ont une correspondance dans LES DEUX tables. Les lignes sans correspondance sont exclues.

> **LEFT JOIN :** retourne TOUTES les lignes de la table de gauche, même si elles n't ont pas de correspondance dans la table de droite. Les colonnes de droite sont NULL pour ces lignes.

```sql
-- ─────────────────────────────────────────────────────────
-- REQUÊTE 03 : Chiffre d'affaires par région
-- Objectif : chiffre d'affaires annuel consolidé par zone
-- ATTENTION : filtrer sur statut = 'Actif' pour éviter
--             d'inclure les contrats résiliés
-- ─────────────────────────────────────────────────────────
SELECT
    c.region,
    COUNT(DISTINCT co.id_contrat)          AS nb_contrats_actifs,
    ROUND(SUM(co.montant_annuel), 2)       AS ca_annuel_eur,
    ROUND(AVG(co.montant_annuel), 2)       AS panier_moyen_eur
FROM clients c
INNER JOIN contrats co ON c.id_client = co.id_client
WHERE co.statut = 'Actif'
GROUP BY c.region
ORDER BY ca_annuel_eur DESC;
```

```sql
-- ─────────────────────────────────────────────────────────
-- REQUÊTE 04 : Clients sans aucun contrat (orphelins)
-- Objectif : contrôle qualité — détecter les anomalies
-- ─────────────────────────────────────────────────────────
SELECT
    c.id_client,
    c.nom_client,
    c.statut,
    c.date_creation
FROM clients c
LEFT JOIN contrats co ON c.id_client = co.id_client
WHERE co.id_contrat IS NULL
  AND c.statut = 'Actif';
-- Ces clients actifs sans contrat méritent investigation
```

### C. CTE — Requêtes structurées et lisibles

> **CTE (Common Table Expression — Expression de Table Commune) :** bloc de requête nommé et temporaire, défini avec le mot-clé `WITH`. Il permet de décomposer une requête complexe en étapes lisibles, comme des variables intermédiaires.

```sql
-- ─────────────────────────────────────────────────────────
-- REQUÊTE 05 : Taux d'impayés par région
-- Objectif : identifier les zones à risque
-- Structure : CTE pour séparer les calculs par étape
-- ─────────────────────────────────────────────────────────
WITH paiements_par_contrat AS (
    -- Étape 1 : agréger les paiements par contrat
    SELECT
        id_contrat,
        COUNT(id_paiement)                          AS nb_paiements,
        SUM(CASE WHEN statut = 'Impayé' THEN 1 ELSE 0 END) AS nb_impayes,
        SUM(CASE WHEN statut = 'Impayé' THEN montant ELSE 0 END) AS montant_impaye
    FROM paiements
    GROUP BY id_contrat
),
contrats_avec_region AS (
    -- Étape 2 : joindre avec la région du client
    SELECT
        co.id_contrat,
        cl.region,
        co.montant_annuel,
        ppc.nb_impayes,
        ppc.montant_impaye
    FROM contrats co
    INNER JOIN clients cl ON co.id_client = cl.id_client
    LEFT JOIN paiements_par_contrat ppc ON co.id_contrat = ppc.id_contrat
    WHERE co.statut = 'Actif'
)
-- Étape 3 : calculer le taux d'impayés par région
SELECT
    region,
    COUNT(id_contrat)                                       AS nb_contrats,
    SUM(nb_impayes)                                         AS total_impayes,
    ROUND(SUM(montant_impaye), 2)                           AS montant_total_impaye,
    ROUND(SUM(montant_impaye) / SUM(montant_annuel) * 100, 2) AS taux_impaye_pct
FROM contrats_avec_region
GROUP BY region
ORDER BY taux_impaye_pct DESC;
```

> **À retenir — Pourquoi utiliser les CTE ?**
> Une requête avec 3 sous-requêtes imbriquées est illisible. Une requête avec 3 CTE nommées est documentée, testable étape par étape, et maintenable. Les CTE rendent le SQL aussi lisible que du Python bien structuré.

### D. Fonctions fenêtres — Calculs glissants et classements

> **Fonction fenêtre (Window Function) :** fonction SQL qui effectue un calcul sur un groupe de lignes liées à la ligne courante, SANS réduire le nombre de lignes comme GROUP BY le ferait. Elle est introduite par `OVER (PARTITION BY ... ORDER BY ...)`.

> **PARTITION BY :** découpe les données en groupes indépendants pour le calcul, comme un GROUP BY mais sans réduire les lignes.

> **ORDER BY dans OVER :** définit l'ordre dans lequel le calcul est effectué à l'intérieur de chaque partition.

```sql
-- ─────────────────────────────────────────────────────────
-- REQUÊTE 06 : Classement des clients par CA décroissant
--              au sein de chaque région
-- Objectif : identifier le top client de chaque région
-- ─────────────────────────────────────────────────────────
SELECT
    cl.region,
    cl.nom_client,
    cl.segment,
    ROUND(SUM(co.montant_annuel), 2) AS ca_client,
    RANK() OVER (
        PARTITION BY cl.region
        ORDER BY SUM(co.montant_annuel) DESC
    ) AS rang_dans_region
FROM clients cl
INNER JOIN contrats co ON cl.id_client = co.id_client
WHERE co.statut = 'Actif'
GROUP BY cl.region, cl.nom_client, cl.segment
ORDER BY cl.region, rang_dans_region;
```

> **RANK() :** fonction fenêtre qui attribue un rang à chaque ligne selon un ordre défini. En cas d'égalité, deux lignes reçoivent le même rang, et le rang suivant est sauté (1, 2, 2, 4).

```sql
-- ─────────────────────────────────────────────────────────
-- REQUÊTE 07 : Évolution mensuelle du CA — glissement annuel
-- Objectif : suivre la tendance mois par mois
-- ─────────────────────────────────────────────────────────
WITH ca_mensuel AS (
    SELECT
        STRFTIME('%Y-%m', p.date_paiement) AS mois,
        SUM(p.montant)                      AS ca_mensuel
    FROM paiements p
    WHERE p.statut = 'Payé'
    GROUP BY STRFTIME('%Y-%m', p.date_paiement)
)
SELECT
    mois,
    ROUND(ca_mensuel, 2)                            AS ca_mois,
    ROUND(SUM(ca_mensuel) OVER (
        ORDER BY mois
        ROWS BETWEEN 11 PRECEDING AND CURRENT ROW
    ), 2)                                            AS ca_glissant_12_mois,
    ROUND(ca_mensuel - LAG(ca_mensuel, 12) OVER (
        ORDER BY mois
    ), 2)                                            AS variation_vs_n1
FROM ca_mensuel
ORDER BY mois;
```

> **LAG(colonne, n) :** fonction fenêtre qui retourne la valeur de la colonne n lignes avant la ligne courante. `LAG(ca_mensuel, 12)` retourne la valeur du même mois de l'année précédente.

> **ROWS BETWEEN 11 PRECEDING AND CURRENT ROW :** définit la fenêtre de calcul : les 11 lignes précédentes + la ligne courante = 12 mois glissants.

```sql
-- ─────────────────────────────────────────────────────────
-- REQUÊTE 08 : Part de CA de chaque région (%)
-- Objectif : mesure la contribution relative de chaque zone
-- ─────────────────────────────────────────────────────────
SELECT
    cl.region,
    ROUND(SUM(co.montant_annuel), 2)                        AS ca_region,
    ROUND(SUM(co.montant_annuel) * 100.0 /
          SUM(SUM(co.montant_annuel)) OVER (), 2)            AS part_ca_pct
FROM clients cl
INNER JOIN contrats co ON cl.id_client = co.id_client
WHERE co.statut = 'Actif'
GROUP BY cl.region
ORDER BY ca_region DESC;
```

> **SUM(...) OVER () :** calcule la somme sur TOUTES les lignes du résultat. Diviser le CA d'une région par cette somme totale donne sa part en pourcentage, sans sous-requête séparée.

### E. Analyse de cohortes

> **Cohorte :** groupe de clients ou d'entités partageant une caractéristique commune dans le temps — typiquement, leur date d'entrée. L'analyse de cohortes suit l'évolution de ces groupes pour mesurer la rétention, le churn ou la croissance.

> **Churn :** terme anglais pour "attrition" ou "départ client". Un client "churné" est un client qui a résilié ou cessé d'être actif.

```sql
-- ─────────────────────────────────────────────────────────
-- REQUÊTE 09 : Analyse de cohortes — rétention par année d'entrée
-- Objectif : combien de clients entrés en 2022 sont encore actifs ?
-- ─────────────────────────────────────────────────────────
WITH cohortes AS (
    SELECT
        id_client,
        STRFTIME('%Y', date_creation) AS annee_entree,
        statut
    FROM clients
)
SELECT
    annee_entree,
    COUNT(id_client)                                    AS nb_clients_entres,
    SUM(CASE WHEN statut = 'Actif' THEN 1 ELSE 0 END)  AS nb_encore_actifs,
    ROUND(
        SUM(CASE WHEN statut = 'Actif' THEN 1 ELSE 0 END) * 100.0 / COUNT(id_client),
        1
    )                                                    AS taux_retention_pct
FROM cohortes
GROUP BY annee_entree
ORDER BY annee_entree;
```

### F. Contrôles qualité SQL

> **Erreur fréquente :** oublier les contrôles qualité. Un bon Data Analyst vérifie ses données AVANT de produire les indicateurs. Le SQL permet d'intégrer ces vérifications directement dans le pipeline.

```sql
-- ─────────────────────────────────────────────────────────
-- CONTRÔLE 01 : Détection des doublons dans la table clients
-- Objectif : s'assurer qu'aucun client n'est enregistré deux fois
-- ─────────────────────────────────────────────────────────
SELECT
    nom_client,
    region,
    COUNT(id_client) AS nb_occurrences
FROM clients
GROUP BY nom_client, region
HAVING COUNT(id_client) > 1
ORDER BY nb_occurrences DESC;
-- Si ce résultat est vide : aucun doublon détecté ✓
```

```sql
-- ─────────────────────────────────────────────────────────
-- CONTRÔLE 02 : Dates incohérentes dans les contrats
-- Objectif : détecter les contrats dont la fin est avant le début
-- ─────────────────────────────────────────────────────────
SELECT
    id_contrat,
    id_client,
    date_debut,
    date_fin,
    JULIANDAY(date_fin) - JULIANDAY(date_debut) AS duree_jours
FROM contrats
WHERE date_fin < date_debut
   OR JULIANDAY(date_fin) - JULIANDAY(date_debut) < 0;
-- Si ce résultat est vide : dates cohérentes ✓
```

```sql
-- ─────────────────────────────────────────────────────────
-- CONTRÔLE 03 : Vérification de cohérence CA
-- Objectif : vérifier que le CA SQL = somme des factures
-- Méthode : comparer deux calculs indépendants
-- ─────────────────────────────────────────────────────────
WITH ca_contrats AS (
    SELECT ROUND(SUM(montant_annuel), 2) AS ca_via_contrats
    FROM contrats WHERE statut = 'Actif'
),
ca_paiements AS (
    SELECT ROUND(SUM(montant), 2) AS ca_via_paiements
    FROM paiements WHERE statut = 'Payé'
      AND STRFTIME('%Y', date_paiement) = '2025'
)
SELECT
    ca_via_contrats,
    ca_via_paiements,
    ABS(ca_via_contrats - ca_via_paiements) AS ecart_eur
FROM ca_contrats, ca_paiements;
-- Si ecart_eur est faible : cohérence vérifiée ✓
```

### G. Vues analytiques

> **Vue SQL (VIEW) :** requête enregistrée dans la base de données sous un nom, qui se comporte comme une table virtuelle. On peut l'interroger avec SELECT sans réécrire la requête complexe à chaque fois.

```sql
-- ─────────────────────────────────────────────────────────
-- VUE : vue_reporting_client
-- Objectif : tableau de bord client prêt pour Power BI
-- ─────────────────────────────────────────────────────────
CREATE VIEW IF NOT EXISTS vue_reporting_client AS
SELECT
    cl.id_client,
    cl.nom_client,
    cl.region,
    cl.segment,
    cl.statut                                           AS statut_client,
    cl.date_creation,
    COUNT(DISTINCT co.id_contrat)                       AS nb_contrats,
    ROUND(SUM(co.montant_annuel), 2)                    AS ca_total_eur,
    ROUND(AVG(co.montant_annuel), 2)                    AS ca_moyen_par_contrat,
    MIN(co.date_debut)                                  AS premier_contrat,
    MAX(co.date_fin)                                    AS dernier_contrat_fin,
    SUM(CASE WHEN co.statut = 'Actif' THEN 1 ELSE 0 END) AS nb_contrats_actifs,
    SUM(CASE WHEN p.statut = 'Impayé' THEN p.montant ELSE 0 END) AS montant_impaye
FROM clients cl
LEFT JOIN contrats co ON cl.id_client = co.id_client
LEFT JOIN paiements p ON co.id_contrat = p.id_contrat
GROUP BY cl.id_client, cl.nom_client, cl.region, cl.segment,
         cl.statut, cl.date_creation;

-- Utilisation simple
SELECT * FROM vue_reporting_client
WHERE statut_client = 'Actif'
ORDER BY ca_total_eur DESC
LIMIT 20;
```

---

## 9. DÉMARCHE ÉTAPE PAR ÉTAPE

### Vue d'ensemble

```
ÉTAPE 1 : Exploration de la structure de la base
    ↓
ÉTAPE 2 : Contrôles qualité des données
    ↓
ÉTAPE 3 : Requêtes de base (SELECT, WHERE, GROUP BY)
    ↓
ÉTAPE 4 : Jointures multi-tables
    ↓
ÉTAPE 5 : Indicateurs métier clés (avec CTE)
    ↓
ÉTAPE 6 : Analyses temporelles (fonctions fenêtres)
    ↓
ÉTAPE 7 : Analyse de cohortes
    ↓
ÉTAPE 8 : Création des vues analytiques
    ↓
ÉTAPE 9 : Export vers Power BI ou Python
    ↓
ÉTAPE 10 : Documentation et bibliothèque SQL
```

### Détail de chaque étape

**ÉTAPE 1 — Exploration de la structure (15 min)**

```sql
-- Lister toutes les tables de la base
SELECT name FROM sqlite_master WHERE type='table';

-- Voir la structure d'une table
PRAGMA table_info(clients);

-- Compter les lignes dans chaque table
SELECT 'clients'       AS table_name, COUNT(*) AS nb_lignes FROM clients
UNION ALL
SELECT 'contrats',     COUNT(*) FROM contrats
UNION ALL
SELECT 'paiements',    COUNT(*) FROM paiements
UNION ALL
SELECT 'interventions',COUNT(*) FROM interventions;
```

> **UNION ALL :** combine les résultats de plusieurs requêtes SELECT en les empilant verticalement. Contrairement à UNION (sans ALL), UNION ALL conserve les doublons.

**ÉTAPE 2 — Contrôles qualité (30 min)**

Exécuter les requêtes de contrôle définies en section 8-F :
- Vérifier les doublons
- Vérifier les dates incohérentes
- Vérifier les clés étrangères orphelines
- Vérifier les montants aberrants

```sql
-- Statistiques descriptives rapides sur les montants
SELECT
    MIN(montant_annuel)    AS min_eur,
    MAX(montant_annuel)    AS max_eur,
    ROUND(AVG(montant_annuel), 2) AS moyenne_eur,
    COUNT(*)               AS nb_contrats,
    COUNT(CASE WHEN montant_annuel IS NULL THEN 1 END) AS nb_nulls
FROM contrats;
```

**ÉTAPE 3 — Indicateurs de base (1 h)**

```sql
-- KPI 01 : Vue d'ensemble du portefeuille
SELECT
    COUNT(DISTINCT c.id_client)                         AS nb_clients_total,
    SUM(CASE WHEN c.statut='Actif' THEN 1 ELSE 0 END)  AS nb_clients_actifs,
    COUNT(DISTINCT co.id_contrat)                       AS nb_contrats_total,
    SUM(CASE WHEN co.statut='Actif' THEN 1 ELSE 0 END) AS nb_contrats_actifs,
    ROUND(SUM(CASE WHEN co.statut='Actif'
                   THEN co.montant_annuel ELSE 0 END), 2) AS ca_annuel_eur
FROM clients c
LEFT JOIN contrats co ON c.id_client = co.id_client;
```

**ÉTAPE 4 — Indicateurs avancés (2-3 h)**

Produire les 12 indicateurs métier clés (voir section 10).

**ÉTAPE 5 — Analyses temporelles (1-2 h)**

Fonctions fenêtres, glissements, comparaisons N-1.

**ÉTAPE 6 — Analyse de cohortes (1 h)**

Segmentation des clients par année d'entrée, suivi de la rétention.

**ÉTAPE 7 — Vues analytiques (1 h)**

Créer les vues pour Power BI et Python.

**ÉTAPE 8 — Export et connexion Power BI (1 h)**

```python
import pandas as pd
import sqlite3

# Connexion à la base
conn = sqlite3.connect("data_sample/business_analytics.db")

# Lire la vue de reporting
df_reporting = pd.read_sql_query(
    "SELECT * FROM vue_reporting_client WHERE statut_client = 'Actif'",
    conn
)

# Exporter pour Power BI
df_reporting.to_csv("reports/reporting_client_actif.csv", index=False, encoding="utf-8")
print(f"Export réussi : {len(df_reporting)} clients actifs")
```

**ÉTAPE 9 — Documentation (1 h)**

Documenter chaque requête avec :
- Son objectif métier
- Les tables impliquées
- Les filtres appliqués et pourquoi
- Les résultats attendus

---

## 10. MÉTRIQUES UTILISÉES

### Les 12 indicateurs métier clés

| # | KPI | Formule SQL | Définition | Interprétation |
|---|-----|-------------|------------|----------------|
| 1 | **Nb clients actifs** | `COUNT WHERE statut='Actif'` | Clients avec un statut actif | Taille du portefeuille en cours |
| 2 | **CA annuel** | `SUM(montant_annuel) WHERE statut='Actif'` | Somme des contrats actifs | Revenu annuel attendu |
| 3 | **CA moyen par client** | `CA total / Nb clients actifs` | Valeur moyenne d'un client | Valeur du panier client |
| 4 | **Taux de churn** | `Nb résiliés / Total clients × 100` | Part des clients perdus | Pression concurrentielle |
| 5 | **Taux de rétention** | `100 - taux de churn` | Part des clients conservés | Fidélité du portefeuille |
| 6 | **Taux d'impayés** | `Montant impayé / CA total × 100` | Part des créances non recouvrées | Risque de trésorerie |
| 7 | **Délai moyen de paiement** | `AVG(date_paiement - date_echeance)` | Retard moyen de paiement | Qualité du recouvrement |
| 8 | **Nb contrats par client** | `COUNT contrats / COUNT clients` | Nombre moyen de contrats | Multi-détention, cross-sell |
| 9 | **CA par région** | `SUM par région` | Chiffre d'affaires par zone | Performance géographique |
| 10 | **Part de marché par segment** | `CA segment / CA total × 100` | Contribution par catégorie | Dépendance à un segment |
| 11 | **Évolution mensuelle CA** | `CA mois N vs mois N-1` | Variation mensuelle | Tendance commerciale |
| 12 | **Croissance N vs N-1** | `CA 2025 / CA 2024 - 1` | Taux de croissance annuel | Performance globale |

> **KPI (Key Performance Indicator — Indicateur Clé de Performance) :** mesure qui permet de suivre si une activité atteint ses objectifs. Un bon KPI est mesurable, comparable dans le temps, et actionnable : si le KPI est mauvais, on sait quoi faire.

### Métriques de qualité des requêtes SQL

| Métrique | Ce qu'elle mesure | Seuil acceptable |
|----------|-------------------|-----------------|
| **Temps d'exécution** | Durée de la requête | < 5 secondes pour un reporting standard |
| **Nb de lignes retournées** | Volume du résultat | Cohérent avec la connaissance métier |
| **Taux de NULL** | Part de valeurs manquantes dans le résultat | < 5 % pour les KPI critiques |
| **Écart vs source** | Différence entre deux calculs indépendants | Idéalement 0, acceptable < 0,1 % |
| **Reproductibilité** | Même résultat à chaque exécution sur les mêmes données | 100 % |

---

## 11. RÉSULTATS ATTENDUS (SIMULÉS)

> **Rappel :** tous les chiffres ci-dessous sont **hypothétiques et simulés**. Ils illustrent le type de résultats d'un projet réel sans représenter aucune organisation.

### Tableau de bord synthétique (hypothétique)

| KPI | Valeur simulée | Tendance | Commentaire |
|-----|----------------|----------|-------------|
| Clients actifs | 342 / 500 | +3 % vs N-1 | Croissance saine |
| CA annuel | 8 450 000 € | +7 % vs N-1 | Bonne dynamique |
| CA moyen / client | 24 708 € | Stable | Pas de dérive de valeur |
| Taux de churn | 14,5 % | -1,2 pts vs N-1 | Amélioration fidélisation |
| Taux de rétention | 85,5 % | +1,2 pts | Positif |
| Taux d'impayés | 3,2 % | +0,4 pts | À surveiller |
| Délai moyen paiement | 8,3 jours | -1,1 jour | Amélioration recouvrement |

### Résultats par région (hypothétiques)

| Région | Clients actifs | CA (€) | Part CA (%) | Rang |
|--------|---------------|---------|-------------|------|
| Île-de-France | 112 | 3 200 000 | 37,9 % | 1 |
| PACA | 68 | 1 850 000 | 21,9 % | 2 |
| Auvergne-Rhône-Alpes | 74 | 1 720 000 | 20,4 % | 3 |
| Occitanie | 51 | 980 000 | 11,6 % | 4 |
| Bretagne | 37 | 700 000 | 8,3 % | 5 |

### Résultats de l'analyse de cohortes (hypothétiques)

| Cohorte entrée | Nb clients | Encore actifs | Taux rétention |
|----------------|-----------|---------------|----------------|
| 2020 | 85 | 61 | 71,8 % |
| 2021 | 112 | 84 | 75,0 % |
| 2022 | 128 | 103 | 80,5 % |
| 2023 | 98 | 83 | 84,7 % |
| 2024 | 77 | 11 | 89,6 % (récent) |

*Interprétation : la rétention s'améliore chaque année, signe d'une meilleure qualité d'acquisition.*

---

## 12. VALEUR MÉTIER

### Ce que le projet apporte concrètement

> **Décision métier rendue possible :** Sans pipeline SQL structuré, le directeur commercial reçoit chaque mois un reporting Excel fait à la main en 4 heures, avec des chiffres parfois incohérents d'un analyste à l'autre. Avec ce projet, il reçoit un dashboard Power BI actualisé automatiquement, avec des KPI calculés par des requêtes documentées, testées et reproductibles.

| Valeur | Avant | Après | Impact |
|--------|-------|-------|--------|
| **Temps de production** | 4 h manuelles par mois | 15 min (automatisé) | -94 % de temps |
| **Fiabilité** | Chiffres variables selon l'analyste | Requêtes documentées, reproductibles | Confiance dans les données |
| **Périmètre** | Un Excel par personne | Vue unifiée pour toute l'organisation | Décisions alignées |
| **Réactivité** | Reporting mensuel fixe | Dashboard quotidien possible | Alertes en temps réel |
| **Traçabilité** | Calcul dans la tête de l'analyste | Code SQL versionné sur GitHub | Audit possible |
| **Formation** | Chaque nouvel analyste repart de zéro | Bibliothèque SQL réutilisable | Capitalisation des connaissances |

---

## 13. LIMITES DU PROJET

| Limite | Description | Impact | Mitigation |
|--------|-------------|--------|------------|
| **Qualité des données source** | Si la base est mal alimentée, les requêtes produisent de mauvais indicateurs | KPI faux malgré des requêtes correctes | Contrôles qualité intégrés |
| **Définitions métier non stabilisées** | "Client actif" a 3 définitions selon les équipes | Indicateurs incohérents | Dictionnaire de données |
| **Performances sur gros volumes** | Sur des millions de lignes, les requêtes sans index sont lentes | Inutilisable en production | Indexation, partitionnement |
| **Pas de temps réel** | SQLite est un fichier local, pas une base distribuée | Données non actualisées en continu | Migrer vers PostgreSQL ou BigQuery |
| **SQL ne gère pas tout** | Certaines analyses complexes (ML, NLP) nécessitent Python | Limite du SQL pur | Combiner SQL + Python |
| **Maintenance des vues** | Si le schéma de la base change, les vues peuvent casser | Reporting en panne | Versionner et tester les vues |
| **Accès restreints** | Tous les utilisateurs n'ont pas accès à la base | Dépendance à l'IT | Exporter vers Power BI |

> **Index SQL :** mécanisme qui accélère les recherches dans une table, similaire à l'index d'un livre. Sans index, SQL lit toutes les lignes. Avec un index sur `id_client`, il va directement aux bonnes lignes.

---

## 14. AMÉLIORATIONS POSSIBLES

| Amélioration | Description | Difficulté | Impact |
|-------------|-------------|------------|--------|
| **Migration PostgreSQL** | Passer de SQLite à une vraie base serveur | Moyenne | Performances, multi-utilisateurs |
| **Indexation** | Ajouter des index sur les colonnes de jointure et filtre | Faible | Requêtes 10× plus rapides |
| **Connexion Power BI directe** | Connecter Power BI à la base SQL (pas un CSV) | Faible | Actualisation automatique |
| **dbt (Data Build Tool)** | Outil pour versionner et tester les transformations SQL | Élevée | SQL industriel, testable |
| **Tests automatiques** | Vérifier automatiquement les résultats attendus | Moyenne | Fiabilité du pipeline |
| **BigQuery** | Migrer vers le cloud pour des milliards de lignes | Élevée | Scalabilité |
| **Alertes anomalies** | Requête SQL qui déclenche une alerte si le CA chute > 20 % | Moyenne | Réactivité |
| **Partitionnement temporel** | Organiser les tables par mois pour accélérer les filtres date | Élevée | Performances sur gros volumes |
| **API REST** | Exposer les KPI via une API FastAPI | Élevée | Intégration dans d'autres systèmes |
| **Dictionnaire de données** | Documentation formelle de chaque table et colonne | Faible | Gouvernance des données |

> **dbt (Data Build Tool) :** outil qui permet de versionner les transformations SQL comme du code, d'ajouter des tests de qualité et de documenter automatiquement les modèles. Très utilisé dans les équipes Data Engineering.

> **BigQuery :** entrepôt de données cloud de Google, capable d'analyser des milliards de lignes en quelques secondes. Adapté aux grands volumes de données.

---

## 15. ARCHITECTURE GITHUB RECOMMANDÉE

### Nom du dépôt

```
sql-analytics-business-reporting
```

### Structure des dossiers

```
sql-analytics-business-reporting/
│
├── README.md                          ← Fichier LISEZ-MOI principal
├── requirements.txt                   ← Bibliothèques Python
├── .gitignore                         ← Fichiers à exclure
├── LICENSE                            ← Licence MIT
│
├── data_sample/                       ← Base de données simulée
│   ├── business_analytics.db          ← Base SQLite simulée
│   ├── create_sample_data.py          ← Script de génération
│   └── README_data.md                 ← Description des tables
│
├── sql/                               ← Bibliothèque de requêtes SQL
│   ├── 00_setup/
│   │   ├── create_tables.sql          ← Création des tables
│   │   └── create_views.sql           ← Création des vues
│   ├── 01_controles_qualite/
│   │   ├── check_doublons.sql
│   │   ├── check_dates.sql
│   │   └── check_coherence_ca.sql
│   ├── 02_indicateurs_base/
│   │   ├── kpi_portefeuille.sql
│   │   ├── ca_par_region.sql
│   │   └── clients_actifs.sql
│   ├── 03_indicateurs_avances/
│   │   ├── taux_impayes.sql
│   │   ├── evolution_mensuelle.sql
│   │   └── classement_clients.sql
│   ├── 04_cohortes/
│   │   ├── retention_par_annee.sql
│   │   └── churn_mensuel.sql
│   └── 05_reporting_final/
│       ├── vue_reporting_client.sql
│       └── vue_reporting_region.sql
│
├── notebooks/                         ← Analyses Python + SQL
│   ├── 01_exploration_base.ipynb
│   ├── 02_controles_qualite.ipynb
│   ├── 03_kpi_metier.ipynb
│   ├── 04_analyses_temporelles.ipynb
│   └── 05_export_powerbi.ipynb
│
├── src/                               ← Modules Python réutilisables
│   ├── db_connector.py                ← Connexion à la base
│   ├── run_query.py                   ← Exécution et export des requêtes
│   └── quality_checks.py             ← Contrôles qualité automatiques
│
├── reports/                           ← Rapports exportés
│   ├── kpi_mensuel_YYYY_MM.csv
│   └── rapport_qualite_donnees.md
│
├── figures/                           ← Graphiques
│   ├── ca_par_region.png
│   ├── evolution_mensuelle.png
│   └── retention_cohortes.png
│
├── dashboards/                        ← Fichiers Power BI
│   └── reporting_metier.pbix
│
└── docs/                              ← Documentation
    ├── dictionnaire_donnees.md        ← Définition de chaque table et colonne
    ├── definition_kpi.md              ← Définition métier de chaque KPI
    └── guide_sql_analytique.md        ← Guide pédagogique SQL
```

### Explication des dossiers clés

| Dossier | Pourquoi il est important | Ce qu'il ne faut PAS y mettre |
|---------|--------------------------|-------------------------------|
| `sql/` | Coeur du projet — chaque requête est un fichier séparé, nommé, versionné | Code Python, notebooks, données |
| `data_sample/` | Permettre à quiconque de tester sans accès à une vraie base | Données réelles, fichiers > 10 MB |
| `docs/dictionnaire_donnees.md` | CRITIQUE — sans définition des KPI, le code est incompréhensible | Code source |
| `dashboards/` | Démontrer la compétence Power BI | Données sensibles intégrées dans le .pbix |

---

## 16. README GITHUB COMPLET

```markdown
# SQL Analytics — Business Reporting
## Produire des indicateurs métier fiables depuis une base de données

[![SQL](https://img.shields.io/badge/SQL-SQLite%20%7C%20PostgreSQL-blue)](https://sqlite.org)
[![Python](https://img.shields.io/badge/Python-3.9+-green)](https://python.org)
[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow)](https://powerbi.microsoft.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

> **Auteur :** Emmanuel TSAGUE — Data Analyst / Data Scientist  
> **Domaine :** Business Intelligence, Reporting, Pilotage opérationnel  
> **Données :** Simulées — aucune donnée réelle ou confidentielle

---

## Contexte

Dans la plupart des organisations, des données existent dans des bases relationnelles 
(ERP, CRM, GMAO, facturation), mais le reporting est produit manuellement, lentement,
et de façon incohérente. Ce projet propose une bibliothèque SQL analytique documentée 
pour produire des KPI métier fiables, reproductibles et automatisables.

---

## Problème métier

> "Trois analystes, trois chiffres de CA différents. Le reporting prend 4 heures et 
> personne n'est sûr de quel filtre appliquer."

**Ce projet répond à ces questions :**
- Quel est le CA réel des contrats actifs par région ?
- Quels clients ont des impayés et pour quel montant ?
- Quelle est la rétention par cohorte d'entrée ?
- Comment a évolué le CA mois par mois sur 12 mois glissants ?
- Quels clients sont en risque de churn ?

---

## Base de données

| Table | Description | Lignes (simulées) |
|-------|-------------|------------------|
| `clients` | Clients avec région et segment | 500 |
| `contrats` | Contrats avec montant et statut | 800 |
| `paiements` | Paiements avec statut et montant | ~3 200 |
| `interventions` | Actions et interventions associées | ~2 400 |

> Toutes les données sont **entièrement simulées** à des fins pédagogiques.

---

## Requêtes disponibles

| Dossier | Requêtes |
|---------|----------|
| `sql/01_controles_qualite/` | Détection doublons, dates incohérentes, orphelins |
| `sql/02_indicateurs_base/` | CA, clients actifs, contrats, segments |
| `sql/03_indicateurs_avances/` | Impayés, fonctions fenêtres, classements |
| `sql/04_cohortes/` | Rétention, churn mensuel |
| `sql/05_reporting_final/` | Vues analytiques pour Power BI |

---

## Concepts SQL démontrés

| Concept | Requête illustrant |
|---------|-------------------|
| `SELECT / WHERE / GROUP BY / HAVING` | kpi_portefeuille.sql |
| `INNER JOIN / LEFT JOIN` | ca_par_region.sql |
| `CTE (WITH)` | taux_impayes.sql |
| `Window Functions (RANK, LAG, SUM OVER)` | evolution_mensuelle.sql, classement.sql |
| `Cohortes` | retention_par_annee.sql |
| `Contrôles qualité` | check_doublons.sql, check_dates.sql |
| `Vues (VIEW)` | vue_reporting_client.sql |

---

## Résultats (hypothétiques — simulés)

- 12 KPI métier calculés et documentés
- Temps de reporting : de 4 h manuelles à 15 min automatisées (estimé)
- 0 doublon détecté grâce aux contrôles intégrés
- Dashboard Power BI connecté à la vue SQL

---

## Installation

```bash
git clone https://github.com/emmanuel-tsague/sql-analytics-business-reporting.git
cd sql-analytics-business-reporting
pip install -r requirements.txt

# Générer la base de données simulée
python data_sample/create_sample_data.py
```

---

## Utilisation

```python
import sqlite3
import pandas as pd

conn = sqlite3.connect("data_sample/business_analytics.db")

# Exécuter une requête
df = pd.read_sql_query(
    open("sql/02_indicateurs_base/ca_par_region.sql").read(), conn
)
print(df)
```

Ou directement dans SQLite :
```bash
sqlite3 data_sample/business_analytics.db
.read sql/02_indicateurs_base/ca_par_region.sql
```

---

## Limites

- Base SQLite locale — à migrer vers PostgreSQL pour la production
- Données simulées non représentatives d'un contexte réel
- Pas de temps réel (actualisation manuelle ou planifiée)

---

## Prochaines améliorations

- [ ] Migration vers PostgreSQL avec indexation
- [ ] Connexion Power BI directe (pas via CSV)
- [ ] Tests automatiques des requêtes avec dbt
- [ ] API FastAPI pour exposer les KPI
- [ ] Alertes automatiques sur seuils

---

## Avertissement

> Les données utilisées dans ce projet sont **entièrement simulées**.
> Elles ne représentent aucune organisation réelle, aucun client réel 
> et aucune donnée confidentielle.

---

## Licence

MIT License — voir [LICENSE](LICENSE)

---

*Portfolio Data Science — Emmanuel TSAGUE*
```

---

## 17. VERSION COURTE POUR CV

### Phrase CV Data Analyst (complète)

> Construction d'une bibliothèque SQL analytique pour produire des indicateurs métier fiables : SELECT / WHERE / GROUP BY / HAVING, jointures multi-tables, CTE structurées, fonctions fenêtres (RANK, LAG, SUM OVER), analyse de cohortes, contrôles qualité intégrés, vues analytiques et connexion Power BI — SQLite, PostgreSQL, Python.

### Phrase CV Data Analyst (condensée — 1 ligne)

> SQL analytique : KPI métier, CTE, fonctions fenêtres, cohortes, contrôles qualité, vues SQL, dashboard Power BI.

### Bloc "Projets" du CV

```
PROJET — SQL Analytique pour le Reporting Métier | Portfolio Data | 2025-2026
─────────────────────────────────────────────────────────────────────────────
• Bibliothèque SQL de 20+ requêtes documentées pour produire des KPI métier fiables
• Jointures multi-tables (clients, contrats, paiements, interventions)
• CTE structurées pour la lisibilité et la maintenabilité des requêtes complexes
• Fonctions fenêtres : RANK, LAG, glissements 12 mois, part de marché dynamique
• Analyse de cohortes : rétention par année d'entrée, taux de churn
• Contrôles qualité SQL intégrés : doublons, dates, cohérence CA
• Vues analytiques connectées à Power BI pour le reporting automatisé
• Outils : SQL (SQLite / PostgreSQL), Python, pandas, Power BI
```

---

## 18. VERSION ORALE POUR ENTRETIEN

### Script de réponse (2-3 minutes)

> **Question posée :** "Pouvez-vous me parler d'un projet SQL analytique ?"

---

**[30 secondes — Contexte]**

"J'ai construit une bibliothèque SQL analytique complète pour un cas d'usage de reporting métier. Le contexte : une organisation disposait de données dans plusieurs tables — clients, contrats, paiements, interventions — mais produisait son reporting à la main, lentement, avec des chiffres souvent incohérents entre analystes."

**[40 secondes — Démarche et méthodes]**

"J'ai structuré la démarche en plusieurs niveaux. D'abord, des contrôles qualité SQL pour détecter les doublons, les dates incohérentes et les jointures mal formées. Ensuite, des requêtes progressives : du SELECT / GROUP BY de base jusqu'aux CTE structurées pour les indicateurs complexes, et les fonctions fenêtres pour les analyses temporelles — glissements sur 12 mois, comparaison N-1, classements par région."

**[30 secondes — SQL avancé]**

"Ce qui m'a permis de montrer le SQL analytique avancé, c'est notamment les fonctions LAG pour les comparaisons N-1, RANK OVER PARTITION pour classer les clients au sein de chaque région, et les CTE pour décomposer les requêtes complexes en étapes lisibles. J'ai aussi fait une analyse de cohortes pour mesurer la rétention par année d'entrée."

**[30 secondes — Résultats et valeur]**

"Le résultat final est une bibliothèque de 20 requêtes documentées, des vues analytiques connectées à Power BI, et une réduction estimée du temps de production du reporting de 4 heures à 15 minutes."

**[20 secondes — Limites]**

"Les limites : la base SQLite locale n'est pas adaptée à la production. L'amélioration principale serait la migration vers PostgreSQL avec indexation, et l'utilisation de dbt pour versionner et tester les transformations SQL."

---

### Phrases clés à retenir

- "Les CTE, c'est du SQL lisible et maintenable — comme des fonctions bien nommées en Python."
- "Les fonctions fenêtres permettent de calculer des indicateurs contextuels sans GROUP BY qui écrase les lignes."
- "Sans contrôles qualité SQL intégrés, n'importe quel doublon dans la source gonfle le CA."
- "La jointure multiplicative est l'erreur SQL la plus fréquente et la plus coûteuse en termes de confiance dans les données."

---

## 19. VERSION PORTFOLIO LONGUE

### Fiche projet complète

---

#### RÉSUMÉ EXÉCUTIF

Ce projet construit une bibliothèque SQL analytique professionnelle pour produire des indicateurs métier fiables à partir d'une base de données relationnelle simulée (clients, contrats, paiements, interventions). Il démontre une progression complète : du SELECT basique aux fonctions fenêtres avancées, en passant par les CTE structurées, l'analyse de cohortes et les contrôles qualité intégrés. Le livrable final est un pipeline SQL connecté à Power BI pour un reporting automatisé.

---

#### COMPÉTENCES SQL DÉMONTRÉES

**Niveau 1 — Fondamentaux**
`SELECT` `WHERE` `GROUP BY` `HAVING` `ORDER BY` `DISTINCT` `CASE WHEN`

**Niveau 2 — Jointures**
`INNER JOIN` `LEFT JOIN` Détection d'orphelins Produit cartésien évité

**Niveau 3 — SQL Avancé**
`WITH (CTE)` Requêtes imbriquées Sous-requêtes corrélées

**Niveau 4 — Fonctions Fenêtres**
`RANK()` `DENSE_RANK()` `ROW_NUMBER()` `LAG()` `LEAD()` `SUM() OVER` `PARTITION BY`

**Niveau 5 — Analytique**
Cohortes Rétention Churn Glissement 12 mois Part de marché dynamique

**Niveau 6 — Industrialisation**
Vues (VIEW) Contrôles qualité Documentation Export Python/Power BI

---

#### TRANSFÉRABILITÉ

| Contexte | Application directe |
|---------|---------------------|
| **EDF / Enedis** | Contrats clients, consommations, interventions réseau, facturation |
| **Banque / Finance** | Comptes, transactions, crédits, scoring, conformité |
| **Collectivité** | Bons de travaux, interventions, budgets par service |
| **E-commerce** | Commandes, paniers, LTV client, rétention |
| **Industrie** | Ordres de fabrication, délais, taux de service, qualité |
| **Santé** | Patients, actes, remboursements, délais de prise en charge |

---

## 20. POST LINKEDIN PROFESSIONNEL

---

**SQL analytique : la compétence Data la plus sous-estimée**

Dans beaucoup d'équipes, le reporting mensuel prend 3 à 4 heures.
Trois analystes produisent trois chiffres de CA différents.
Et personne ne sait exactement quel filtre a été appliqué.

Ce n'est pas un problème de données. C'est un problème de méthode SQL.

J'ai construit un cas d'usage complet de SQL analytique sur une base relationnelle simulée : clients, contrats, paiements, interventions.

**Ce que ce projet démontre :**

1. Les contrôles qualité SQL — avant de calculer un KPI, vérifier les doublons, les jointures multiplicatives, les dates incohérentes. Un reporting fiable commence par des données vérifiées.

2. Les CTE (WITH) — décomposer une requête complexe en étapes nommées et lisibles. Le SQL devient aussi structuré que du Python.

3. Les fonctions fenêtres — RANK OVER PARTITION, LAG pour les comparaisons N-1, SUM OVER pour les glissements. Ces fonctions permettent des analyses temporelles impossibles avec GROUP BY seul.

4. L'analyse de cohortes — mesurer la rétention par année d'entrée, suivre le churn dans le temps.

5. Les vues analytiques — une requête complexe enregistrée sous un nom simple, directement consommable par Power BI.

**Résultat simulé :** de 4 heures de reporting manuel à 15 minutes de pipeline automatisé.

SQL n'est pas "juste" une compétence de base. Bien maîtrisé, c'est un outil de pilotage opérationnel puissant.

---

`#SQL` `#DataAnalytics` `#BusinessIntelligence` `#PowerBI` `#DataAnalyst` `#Reporting` `#SQLAnalytique` `#DataScience` `#KPI`

---

## 21. QUESTIONS D'ENTRETIEN AVEC RÉPONSES

### SQL technique

**Q1 : Quelle est la différence entre WHERE et HAVING ?**

> WHERE filtre les lignes AVANT l'agrégation. HAVING filtre les résultats APRÈS l'agrégation. Exemple : `WHERE statut = 'Actif'` filtre les lignes avant de compter. `HAVING COUNT(*) > 10` filtre après le GROUP BY. On ne peut pas utiliser WHERE sur une colonne calculée (alias), mais on peut utiliser HAVING.

**Q2 : Quelle est la différence entre INNER JOIN et LEFT JOIN ?**

> INNER JOIN retourne uniquement les lignes qui ont une correspondance dans les deux tables. LEFT JOIN retourne toutes les lignes de la table de gauche, même si elles n'ont pas de correspondance à droite (les colonnes de droite seront NULL). Dans un contexte d'audit, on utilise LEFT JOIN + WHERE IS NULL pour trouver les "orphelins" : par exemple, les clients sans contrat.

**Q3 : Qu'est-ce qu'une CTE et pourquoi l'utiliser plutôt qu'une sous-requête ?**

> Une CTE (avec `WITH nom AS (...)`) est une requête temporaire nommée, définie avant la requête principale. Elle a trois avantages sur la sous-requête imbriquée : lisibilité (le code se lit de haut en bas comme un texte), réutilisabilité (on peut référencer la même CTE plusieurs fois dans la requête principale), et testabilité (on peut tester chaque CTE indépendamment).

**Q4 : Expliquez la jointure multiplicative et comment la détecter.**

> La jointure multiplicative arrive quand une table est jointe à une autre qui a plusieurs lignes correspondantes, sans agrégation préalable. Exemple : si un client a 5 contrats et qu'on joint clients à contrats sans GROUP BY, chaque ligne client est répétée 5 fois. Résultat : le CA est multiplié par 5. Pour détecter, comparer le nombre de lignes avant et après la JOIN avec `COUNT(*)`.

**Q5 : Qu'est-ce qu'une fonction fenêtre ? Donnez un exemple.**

> Une fonction fenêtre effectue un calcul sur un groupe de lignes sans réduire le nombre de lignes comme GROUP BY. Elle utilise `OVER (PARTITION BY ... ORDER BY ...)`. Exemple : `RANK() OVER (PARTITION BY region ORDER BY ca DESC)` attribue un rang à chaque client au sein de sa région, du plus grand CA au plus petit, sans perdre les autres colonnes du client.

**Q6 : Comment calculer la variation d'un mois sur l'autre en SQL ?**

> Avec la fonction LAG. `LAG(ca_mensuel, 1) OVER (ORDER BY mois)` retourne le CA du mois précédent pour chaque ligne. La variation est alors `ca_mensuel - LAG(ca_mensuel, 1) OVER (ORDER BY mois)`. Pour la variation en pourcentage : `(ca_mensuel - LAG(...)) / LAG(...) * 100`.

**Q7 : Qu'est-ce qu'une vue SQL et quand l'utiliser ?**

> Une vue est une requête enregistrée dans la base de données sous un nom, accessible comme une table. On l'utilise quand : une requête complexe est utilisée fréquemment, on veut simplifier l'accès pour les utilisateurs non-techniciens (Power BI), ou on veut définir une couche "sémantique" entre la base brute et les utilisateurs. La vue ne stocke pas les données, elle exécute la requête à chaque appel.

**Q8 : Comment faire une analyse de cohortes en SQL ?**

> On extrait d'abord la "cohorte" de chaque entité — par exemple l'année d'entrée du client : `STRFTIME('%Y', date_creation)`. Ensuite, on joint avec le statut actuel pour compter combien sont encore actifs. Enfin, on divise pour obtenir un taux de rétention. L'analyse de cohortes répond à : "Sur 100 clients entrés en 2022, combien sont encore actifs aujourd'hui ?"

### Questions métier SQL

**Q9 : Comment garantir qu'un KPI SQL est fiable ?**

> En quatre étapes : (1) définir précisément le périmètre dans le dictionnaire de données — qu'est-ce qu'un "client actif" exactement ? (2) écrire les contrôles qualité avant le calcul — doublons, NULL, dates incohérentes ; (3) comparer le résultat SQL avec une source de référence connue ; (4) versionner les requêtes sur GitHub pour que le calcul soit traçable et reproductible.

**Q10 : Comment connecter vos résultats SQL à Power BI ?**

> Trois méthodes : (1) export CSV via Python (`pd.read_sql().to_csv()`), que Power BI importe — simple mais non actualisé automatiquement ; (2) connexion directe Power BI → base de données SQL (PostgreSQL, SQL Server, BigQuery) pour une actualisation automatique ; (3) utiliser Power Query dans Power BI pour écrire les transformations SQL directement dans l'outil.

**Q11 : Qu'est-ce que le taux de churn et comment le calculer en SQL ?**

> Le taux de churn mesure la proportion de clients perdus sur une période. En SQL : `COUNT(clients résiliés sur la période) / COUNT(clients en début de période) × 100`. La définition précise importe : "résilié" peut signifier statut = 'Résilié', ou date_resiliation dans la période, ou absence de paiement depuis N mois. Le choix de la définition doit être documenté.

---

## 22. COMPÉTENCES DÉMONTRÉES

| Compétence | Preuve dans le projet | Valeur pour l'entreprise | Phrase CV |
|-----------|----------------------|--------------------------|-----------|
| **SQL fondamental** | SELECT, WHERE, GROUP BY, HAVING | Interroger n'importe quelle base | "Maîtrise SQL : requêtes analytiques sur bases relationnelles" |
| **SQL avancé (CTE)** | WITH pour structurer les requêtes | Code SQL maintenable et lisible | "SQL avancé : CTE, sous-requêtes, requêtes modulaires" |
| **Fonctions fenêtres** | RANK, LAG, SUM OVER PARTITION | Analyses temporelles et classements | "Fonctions fenêtres SQL : LAG, RANK, glissements temporels" |
| **Jointures multi-tables** | 4 tables jointes avec contrôle | Vue unifiée des données | "Jointures SQL multi-tables sans doublons ni pertes" |
| **Analyse de cohortes** | Rétention par année d'entrée | Compréhension du comportement client | "Analyse de cohortes SQL pour le suivi de rétention" |
| **Contrôle qualité** | Requêtes de vérification intégrées | Confiance dans les indicateurs | "Intégration de contrôles qualité SQL dans les pipelines" |
| **Vues analytiques** | VIEW pour Power BI | Couche sémantique réutilisable | "Création de vues SQL pour simplifier le reporting BI" |
| **Python + SQL** | pandas.read_sql_query | Automatisation du reporting | "Intégration SQL + Python pour pipelines analytiques" |
| **Power BI** | Connexion à la base, dashboard | Adoption par les équipes | "Dashboard Power BI connecté à des requêtes SQL" |
| **Documentation** | Dictionnaire KPI, README | Capitalisation, onboarding | "Documentation métier des indicateurs SQL" |
| **GitHub** | Bibliothèque versionnée | Traçabilité, collaboration | "Bibliothèque SQL versionnée sur GitHub" |
| **Communication** | Fiche portfolio, entretien | Lien technique / métier | "Vulgarisation des analyses SQL aux parties prenantes" |

---

## 23. TABLEAU COMPÉTENCE / PREUVE / VALEUR / PHRASE CV

(Voir section 22 ci-dessus — tableau complet)

### Résumé condensé

```
COMPÉTENCES CLÉS DÉMONTRÉES — SQL ANALYTIQUE
──────────────────────────────────────────────────────────────────────
SQL         : SELECT · WHERE · GROUP BY · HAVING · DISTINCT · CASE WHEN
Jointures   : INNER JOIN · LEFT JOIN · Détection orphelins
SQL Avancé  : WITH (CTE) · Sous-requêtes · Requêtes structurées
Fenêtres    : RANK · DENSE_RANK · LAG · LEAD · SUM OVER · PARTITION BY
Analytique  : Cohortes · Rétention · Churn · Glissement 12 mois
Qualité     : Contrôles doublons · Dates · Cohérence · Jointure multiplicative
Vues        : VIEW analytiques pour Power BI
Outils      : SQLite · PostgreSQL · Python · pandas · Power BI
Professionnel: GitHub · Documentation · Dictionnaire KPI
```

---

## 24. CONSEILS POUR PUBLIER SUR GITHUB

### Checklist avant publication

- [ ] **Fichiers SQL séparés** : une requête = un fichier `.sql` nommé de manière explicite
- [ ] **Headers SQL standardisés** : chaque fichier commence par un commentaire décrivant l'objectif, les tables utilisées et les filtres appliqués
- [ ] **Base simulée scriptée** : le script `create_sample_data.py` permet de recréer la base sans données réelles
- [ ] **README complet** : titre, contexte, tables, requêtes disponibles, installation, utilisation
- [ ] **Dictionnaire de données** : `docs/dictionnaire_donnees.md` définit chaque table et colonne
- [ ] **Définition des KPI** : `docs/definition_kpi.md` précise la définition métier de chaque indicateur
- [ ] **requirements.txt** : inclure pandas, sqlite3 (standard Python), jupyter
- [ ] **.gitignore** : exclure les bases `.db` volumineuses si nécessaire
- [ ] **Aucune donnée réelle** : vérifier que la base simulée ne contient aucune donnée réelle
- [ ] **Notebooks nettoyés** : exécuter Kernel > Restart & Run All avant le commit

### Format standard pour les fichiers SQL

```sql
-- ═══════════════════════════════════════════════════════════════════
-- FICHIER    : ca_par_region.sql
-- OBJECTIF   : Chiffre d'affaires annuel des contrats actifs par région
-- TABLES     : clients (c), contrats (co)
-- FILTRES    : co.statut = 'Actif' uniquement
-- RÉSULTAT   : 1 ligne par région, triée par CA décroissant
-- AUTEUR     : Emmanuel TSAGUE
-- ═══════════════════════════════════════════════════════════════════

SELECT
    c.region,
    COUNT(DISTINCT co.id_contrat)    AS nb_contrats_actifs,
    ROUND(SUM(co.montant_annuel), 2) AS ca_annuel_eur,
    ROUND(AVG(co.montant_annuel), 2) AS panier_moyen_eur
FROM clients c
INNER JOIN contrats co ON c.id_client = co.id_client
WHERE co.statut = 'Actif'
GROUP BY c.region
ORDER BY ca_annuel_eur DESC;
```

### Contenu du `requirements.txt`

```
pandas>=2.0.0
numpy>=1.24.0
matplotlib>=3.7.0
seaborn>=0.12.0
jupyter>=1.0.0
# sqlite3 est inclus dans Python standard — pas besoin de l'ajouter
```

### Mots anglais GitHub traduits

| Terme anglais | Traduction | Explication |
|--------------|-----------|-------------|
| `repository` | Dépôt | Espace de stockage du projet sur GitHub |
| `README` | Fichier LISEZ-MOI | Page d'accueil du projet sur GitHub |
| `commit` | Validation | Enregistrement d'une modification dans l'historique |
| `push` | Envoi | Envoyer les commits locaux vers GitHub |
| `branch` | Branche | Version parallèle pour travailler sans modifier le code principal |
| `pull request` | Demande de fusion | Demande d'intégrer une branche dans la branche principale |
| `issues` | Tickets | Liste des problèmes ou améliorations à traiter |
| `fork` | Fourche | Copie personnelle d'un projet public pour le modifier |

---

## ANNEXE — ENCADRÉS DE SYNTHÈSE

---

> **À retenir — La règle d'or du SQL analytique**
> Avant d'écrire une requête, répondre à trois questions : (1) Quel est le grain attendu (une ligne par client ? par mois ? par région ?) (2) Quels filtres s'appliquent (contrats actifs seulement ? période précise ?) (3) Y a-t-il un risque de doublon ou de jointure multiplicative ? Ces trois questions évitent 80 % des erreurs.

---

> **Erreur fréquente — La jointure qui gonfle le CA**
> Joindre `clients` à `contrats` sans GROUP BY ou sans DISTINCT donne une ligne par contrat pour chaque client. Si un client a 5 contrats, sa ligne est répétée 5 fois. Quand on additionne ensuite un champ de la table clients (ex : score), on l'additionne 5 fois. Toujours vérifier `COUNT(*)` avant et après une jointure.

---

> **Décision métier rendue possible — Un seul chiffre de CA**
> Sans ce projet, trois analystes peuvent calculer trois CA différents selon leurs filtres. Avec une vue SQL documentée et versionnée sur GitHub, il existe une seule définition du CA actif, partagée par toute l'organisation, traçable dans le code, et actualisable automatiquement dans Power BI.

---

> **Pourquoi ce choix technique ? — CTE plutôt que sous-requêtes imbriquées**
> Une sous-requête imbriquée `SELECT ... FROM (SELECT ... FROM (SELECT ...))` est difficile à lire, à tester et à maintenir. Une CTE `WITH etape1 AS (...), etape2 AS (...) SELECT ...` est lisible de haut en bas, testable étape par étape, et réutilisable dans la même requête. En SQL analytique, les CTE sont la marque d'un code professionnel.

---

> **À retenir — SQL + Python = le duo du Data Analyst**
> SQL extrait et transforme les données dans la base. Python les analyse, les visualise et les exporte. La bonne pratique : faire le maximum dans SQL (filtres, jointures, agrégations) pour ne ramener à Python que les données déjà préparées. Moins de données à manipuler en Python = code plus rapide et plus propre.

---

*Fin du document — Emmanuel TSAGUE — Portfolio Data Science — SQL Analytique*

---

**Mots-clés pour le référencement :**  
SQL analytique, SQL avancé, CTE, WITH, fonctions fenêtres, RANK, LAG, PARTITION BY, jointures SQL, GROUP BY, HAVING, analyse de cohortes, rétention, churn, KPI, reporting, Power BI, Python, pandas, SQLite, PostgreSQL, Data Analyst, portfolio, Emmanuel TSAGUE
