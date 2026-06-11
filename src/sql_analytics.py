import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


def run_query(db_path, query):
    conn = sqlite3.connect(str(db_path))
    result = pd.read_sql(query, conn)
    conn.close()
    return result


# ── Reporting queries ────────────────────────────────────────────────────────

MONTHLY_REVENUE_SQL = """
SELECT year, month,
       SUM(revenue)                                  AS revenue,
       SUM(margin)                                   AS margin,
       COUNT(DISTINCT order_id)                      AS nb_orders,
       COUNT(DISTINCT customer_id)                   AS nb_customers,
       ROUND(SUM(revenue)/COUNT(DISTINCT order_id),2) AS avg_order_value
FROM orders
GROUP BY year, month
ORDER BY year, month
"""

TOP_PRODUCTS_SQL = """
SELECT p.product_name, p.category,
       SUM(o.revenue)   AS revenue_total,
       SUM(o.margin)    AS margin_total,
       SUM(o.quantity)  AS qty_total,
       COUNT(*)         AS nb_orders
FROM orders o
JOIN products p USING (product_id)
GROUP BY p.product_id
ORDER BY revenue_total DESC
LIMIT 15
"""

CUSTOMER_SEGMENT_SQL = """
SELECT c.segment, c.region,
       COUNT(DISTINCT o.customer_id) AS nb_clients,
       SUM(o.revenue)                AS revenue_total,
       AVG(o.revenue)                AS avg_order,
       SUM(o.margin)                 AS margin_total
FROM orders o
JOIN customers c USING (customer_id)
GROUP BY c.segment, c.region
ORDER BY revenue_total DESC
"""

# Window-function analysis (SQLite 3.25+ supports them)
RANKING_SQL = """
WITH monthly AS (
    SELECT year, month, category,
           SUM(revenue) AS rev
    FROM orders
    GROUP BY year, month, category
),
ranked AS (
    SELECT *,
           RANK() OVER (PARTITION BY year, month ORDER BY rev DESC) AS rk,
           SUM(rev) OVER (PARTITION BY year, month) AS total_month_rev,
           ROUND(rev * 100.0 / SUM(rev) OVER (PARTITION BY year, month), 2) AS pct
    FROM monthly
)
SELECT * FROM ranked WHERE rk <= 3
ORDER BY year, month, rk
"""

YOY_SQL = """
WITH yearly AS (
    SELECT year, SUM(revenue) AS rev
    FROM orders GROUP BY year
),
prev AS (
    SELECT year, rev,
           LAG(rev) OVER (ORDER BY year) AS prev_rev
    FROM yearly
)
SELECT year, rev,
       ROUND((rev - prev_rev) / prev_rev * 100, 2) AS yoy_growth_pct
FROM prev
"""


def monthly_kpis(db_path):
    return run_query(db_path, MONTHLY_REVENUE_SQL)


def top_products(db_path):
    return run_query(db_path, TOP_PRODUCTS_SQL)


def segment_analysis(db_path):
    return run_query(db_path, CUSTOMER_SEGMENT_SQL)


def category_ranking(db_path):
    return run_query(db_path, RANKING_SQL)


def yoy_growth(db_path):
    return run_query(db_path, YOY_SQL)


def plot_reporting_dashboard(db_path):
    monthly = monthly_kpis(db_path)
    monthly['period'] = monthly['year'].astype(str) + '-' + monthly['month'].astype(str).str.zfill(2)

    fig, axes = plt.subplots(2, 2, figsize=(15, 9))

    # Monthly revenue
    axes[0, 0].plot(range(len(monthly)), monthly['revenue'] / 1000, color='#2196F3', lw=2)
    axes[0, 0].fill_between(range(len(monthly)), monthly['revenue'] / 1000, alpha=0.2)
    axes[0, 0].set_title('Chiffre d\'affaires mensuel (k€)'); axes[0, 0].set_xlabel('Mois')
    axes[0, 0].set_xticks(range(0, len(monthly), 6))
    axes[0, 0].set_xticklabels(monthly['period'].iloc[::6], rotation=45)

    # Monthly margin
    axes[0, 1].bar(range(len(monthly)), monthly['margin'] / 1000,
                   color='#4CAF50', alpha=0.8)
    axes[0, 1].set_title('Marge mensuelle (k€)'); axes[0, 1].set_xlabel('Mois')

    # Top products
    top = top_products(db_path).head(10)
    axes[1, 0].barh(top['product_name'], top['revenue_total'] / 1000,
                    color='#FF9800', edgecolor='white')
    axes[1, 0].set_title('Top 10 produits (CA k€)')

    # Segment revenue
    seg = segment_analysis(db_path).groupby('segment')['revenue_total'].sum()
    axes[1, 1].pie(seg.values, labels=seg.index, autopct='%1.1f%%',
                   colors=['#2196F3', '#4CAF50', '#FF9800'])
    axes[1, 1].set_title('CA par segment client')

    plt.suptitle('Tableau de bord analytique — SQL Reporting', fontweight='bold', fontsize=13)
    plt.tight_layout(); plt.show()
