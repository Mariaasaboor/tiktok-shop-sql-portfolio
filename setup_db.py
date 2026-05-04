import sqlite3
import random
import os
from datetime import date, timedelta

random.seed(42)

# ── helpers ───────────────────────────────────────────────────────────────────

def random_date(start, end):
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))

def weighted_choice(options, weights):
    total = sum(weights)
    r = random.uniform(0, total)
    running = 0
    for opt, w in zip(options, weights):
        running += w
        if r <= running:
            return opt

# ── data definitions ──────────────────────────────────────────────────────────

CATEGORIES = [
    (1, "Beauty & Personal Care"),
    (2, "Fashion & Apparel"),
    (3, "Electronics"),
    (4, "Home & Kitchen"),
    (5, "Health & Wellness"),
    (6, "Food & Beverages"),
    (7, "Sports & Outdoors"),
    (8, "Books & Education"),
]

SELLERS = [
    (1,  "GlowUp Beauty",        1, "2021-03-15", "UK"),
    (2,  "TrendSetterz",         2, "2021-06-20", "UK"),
    (3,  "TechDrop Official",    3, "2020-11-01", "UK"),
    (4,  "HomeVibes Co",         4, "2022-01-10", "UK"),
    (5,  "NaturalMe",            5, "2021-09-05", "UK"),
    (6,  "SnackBox UK",          6, "2022-03-22", "UK"),
    (7,  "FitLife Store",        7, "2021-12-01", "UK"),
    (8,  "MindBooks",            8, "2022-05-14", "UK"),
    (9,  "KBeauty Direct",       1, "2022-07-08", "South Korea"),
    (10, "StreetStyle Hub",      2, "2021-04-30", "UK"),
    (11, "GadgetZone",           3, "2020-08-15", "China"),
    (12, "CozyNest",             4, "2022-02-18", "UK"),
    (13, "PureWellness",         5, "2021-10-12", "UK"),
    (14, "CrunchTime Snacks",    6, "2022-06-01", "UK"),
    (15, "ProSport Direct",      7, "2021-07-19", "UK"),
]

PRODUCTS = [
    (1,  "Vitamin C Serum 30ml",          1,  1, 24.99,  180),
    (2,  "Retinol Night Cream",           1,  1, 34.99,   95),
    (3,  "Oversized Blazer",              2,  2, 49.99,  220),
    (4,  "Ribbed Knit Co-ord Set",        2, 10, 39.99,  310),
    (5,  "Wireless Earbuds Pro",          3,  3, 79.99,   85),
    (6,  "Phone Stand Magnetic",          3, 11, 14.99,  500),
    (7,  "Aesthetic Desk Lamp",           4,  4, 44.99,  145),
    (8,  "Glass Water Bottle 1L",         4, 12, 19.99,  380),
    (9,  "Collagen Gummies",              5,  5, 29.99,  270),
    (10, "Matcha Powder Ceremonial",      6,  6, 22.99,  190),
    (11, "Resistance Bands Set",          7,  7, 17.99,  420),
    (12, "Yoga Mat Premium",              7, 15, 34.99,  155),
    (13, "The Psychology of Money",       8,  8, 12.99,  300),
    (14, "Rice Toner Essence",            1,  9, 18.99,  440),
    (15, "Cargo Wide-Leg Trousers",       2, 10, 44.99,  200),
    (16, "LED Strip Lights 5m",           3, 11, 24.99,  600),
    (17, "Bamboo Cutting Board Set",      4, 12, 29.99,  175),
    (18, "Ashwagandha Capsules 90ct",     5, 13, 19.99,  320),
    (19, "Korean Ramen Variety Pack",     6, 14, 15.99,  410),
    (20, "Foam Roller Deep Tissue",       7, 15, 27.99,  280),
]

# ── generate orders ───────────────────────────────────────────────────────────

def make_orders(n=2000):
    start = date(2023, 1, 1)
    end   = date(2023, 12, 31)

    # product weights — some products sell more
    p_ids     = [p[0] for p in PRODUCTS]
    p_weights = [p[5] for p in PRODUCTS]   # stock_qty used as popularity proxy

    statuses = ["completed", "completed", "completed", "completed",
                "refunded", "cancelled"]
    s_weights = [40, 40, 40, 40, 10, 10]

    orders, items = [], []
    order_id = 1
    item_id  = 1

    for _ in range(n):
        order_date = random_date(start, end)
        # weekend boost
        if order_date.weekday() >= 4:
            if random.random() < 0.3:
                pass  # keep going — natural spread
        status = weighted_choice(statuses, s_weights)

        # 1-3 items per order
        n_items = random.choices([1, 2, 3], weights=[60, 30, 10])[0]
        chosen  = random.sample(range(len(p_ids)), k=min(n_items, len(p_ids)))
        total   = 0.0

        for c in chosen:
            pid   = p_ids[c]
            price = PRODUCTS[c][4]
            qty   = random.randint(1, 3)
            line  = round(price * qty, 2)
            total += line
            items.append((item_id, order_id, pid, qty, price, line))
            item_id += 1

        total = round(total, 2)
        orders.append((order_id, order_date.isoformat(), status, total,
                       random.randint(1, 15)))   # seller_id
        order_id += 1

    return orders, items


# ── build database ────────────────────────────────────────────────────────────

def build_db(path="data/tiktok_shop.db"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path):
        os.remove(path)

    conn = sqlite3.connect(path)
    c    = conn.cursor()

    c.executescript("""
        CREATE TABLE categories (
            category_id   INTEGER PRIMARY KEY,
            category_name TEXT NOT NULL
        );

        CREATE TABLE sellers (
            seller_id      INTEGER PRIMARY KEY,
            seller_name    TEXT NOT NULL,
            category_id    INTEGER,
            joined_date    TEXT,
            country        TEXT,
            FOREIGN KEY (category_id) REFERENCES categories(category_id)
        );

        CREATE TABLE products (
            product_id    INTEGER PRIMARY KEY,
            product_name  TEXT NOT NULL,
            category_id   INTEGER,
            seller_id     INTEGER,
            price         REAL,
            stock_qty     INTEGER,
            FOREIGN KEY (category_id) REFERENCES categories(category_id),
            FOREIGN KEY (seller_id)   REFERENCES sellers(seller_id)
        );

        CREATE TABLE orders (
            order_id     INTEGER PRIMARY KEY,
            order_date   TEXT,
            status       TEXT,
            total_amount REAL,
            seller_id    INTEGER,
            FOREIGN KEY (seller_id) REFERENCES sellers(seller_id)
        );

        CREATE TABLE order_items (
            item_id    INTEGER PRIMARY KEY,
            order_id   INTEGER,
            product_id INTEGER,
            quantity   INTEGER,
            unit_price REAL,
            line_total REAL,
            FOREIGN KEY (order_id)   REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        );
    """)

    c.executemany("INSERT INTO categories VALUES (?,?)", CATEGORIES)
    c.executemany("INSERT INTO sellers VALUES (?,?,?,?,?)", SELLERS)
    c.executemany("INSERT INTO products VALUES (?,?,?,?,?,?)", PRODUCTS)

    orders, items = make_orders(2000)
    c.executemany("INSERT INTO orders VALUES (?,?,?,?,?)", orders)
    c.executemany("INSERT INTO order_items VALUES (?,?,?,?,?,?)", items)

    conn.commit()

    # verify
    print(f"categories : {c.execute('SELECT COUNT(*) FROM categories').fetchone()[0]}")
    print(f"sellers    : {c.execute('SELECT COUNT(*) FROM sellers').fetchone()[0]}")
    print(f"products   : {c.execute('SELECT COUNT(*) FROM products').fetchone()[0]}")
    print(f"orders     : {c.execute('SELECT COUNT(*) FROM orders').fetchone()[0]}")
    print(f"order_items: {c.execute('SELECT COUNT(*) FROM order_items').fetchone()[0]}")
    conn.close()
    print(f"\ndatabase saved to {path}")


if __name__ == "__main__":
    build_db()
