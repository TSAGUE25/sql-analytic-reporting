import numpy as np
import pandas as pd
import sqlite3
from pathlib import Path


def generate_sales_data(n_orders=20000, seed=42):
    rng = np.random.default_rng(seed)

    products = pd.DataFrame({
        'product_id':   range(1, 51),
        'product_name': [f'Produit_{i:02d}' for i in range(1, 51)],
        'category':     rng.choice(['Electronique', 'Vetements', 'Alimentation',
                                    'Sport', 'Maison'], 50),
        'unit_price':   np.clip(rng.lognormal(3.5, 1.0, 50), 5, 500).round(2),
        'marge_pct':    rng.integers(10, 50, 50),
    })

    customers = pd.DataFrame({
        'customer_id': range(1, 1001),
        'region':      rng.choice(['Nord', 'Sud', 'Est', 'Ouest', 'Centre', 'Ile-de-France'],
                                  1000),
        'segment':     rng.choice(['Grand_Compte', 'PME', 'Particulier'], 1000,
                                  p=[0.10, 0.30, 0.60]),
        'anciennete_ans': rng.integers(0, 15, 1000),
    })

    dates = pd.date_range('2020-01-01', '2023-12-31', freq='D')
    order_dates = rng.choice(dates, n_orders)

    orders = pd.DataFrame({
        'order_id':    range(1, n_orders + 1),
        'customer_id': rng.integers(1, 1001, n_orders),
        'product_id':  rng.integers(1, 51, n_orders),
        'date':        order_dates,
        'quantity':    rng.integers(1, 20, n_orders),
        'discount_pct': rng.choice([0, 0, 0, 5, 10, 15, 20], n_orders),
    })
    orders = orders.merge(products[['product_id', 'unit_price', 'marge_pct', 'category']],
                          on='product_id')
    orders['revenue'] = (orders['quantity'] * orders['unit_price']
                         * (1 - orders['discount_pct'] / 100)).round(2)
    orders['margin']  = (orders['revenue'] * orders['marge_pct'] / 100).round(2)
    orders['year']    = pd.DatetimeIndex(orders['date']).year
    orders['month']   = pd.DatetimeIndex(orders['date']).month
    orders['quarter'] = pd.DatetimeIndex(orders['date']).quarter
    orders.drop(columns=['unit_price', 'marge_pct'], inplace=True)

    return orders, products, customers


def load_or_generate(db_path, seed=42):
    path = Path(db_path)
    if path.exists():
        conn = sqlite3.connect(str(path))
        orders    = pd.read_sql('SELECT * FROM orders',    conn)
        products  = pd.read_sql('SELECT * FROM products',  conn)
        customers = pd.read_sql('SELECT * FROM customers', conn)
        conn.close()
        return orders, products, customers

    orders, products, customers = generate_sales_data(seed=seed)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(path))
    orders.to_sql('orders',    conn, if_exists='replace', index=False)
    products.to_sql('products',  conn, if_exists='replace', index=False)
    customers.to_sql('customers', conn, if_exists='replace', index=False)
    conn.close()
    return orders, products, customers
