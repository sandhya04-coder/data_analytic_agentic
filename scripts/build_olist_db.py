from pathlib import Path
import sqlite3
import zipfile
import pandas as pd

# Update this path if your downloaded Kaggle zip is named differently
ZIP_PATH = Path(r"C:/Users/sandh/Downloads/archive (2).zip") 
OUT_DB_PATH = Path(__file__).resolve().parents[1] / "database" / "olist.sqlite"

TABLE_NAME_MAP = {
    "olist_orders_dataset.csv": "orders",
    "olist_order_items_dataset.csv": "order_items",
    "olist_order_payments_dataset.csv": "order_payments",
    "olist_order_reviews_dataset.csv": "order_reviews",
    "olist_customers_dataset.csv": "customers",
    "olist_products_dataset.csv": "products",
    "olist_sellers_dataset.csv": "sellers",
    "olist_geolocation_dataset.csv": "geolocation",
    "product_category_name_translation.csv": "category_translation",
}

INDEX_STATEMENTS = [
    "CREATE INDEX IF NOT EXISTS idx_orders_customer ON orders(customer_id);",
    "CREATE INDEX IF NOT EXISTS idx_orders_purchase_ts ON orders(order_purchase_timestamp);",
    "CREATE INDEX IF NOT EXISTS idx_items_order ON order_items(order_id);",
    "CREATE INDEX IF NOT EXISTS idx_items_product ON order_items(product_id);",
    "CREATE INDEX IF NOT EXISTS idx_items_seller ON order_items(seller_id);",
    "CREATE INDEX IF NOT EXISTS idx_payments_order ON order_payments(order_id);",
    "CREATE INDEX IF NOT EXISTS idx_reviews_order ON order_reviews(order_id);",
    "CREATE INDEX IF NOT EXISTS idx_customers_state ON customers(customer_state);",
    "CREATE INDEX IF NOT EXISTS idx_sellers_state ON sellers(seller_state);",
]


def build_olist_sqlite(zip_path: Path = ZIP_PATH, db_path: Path = OUT_DB_PATH) -> None:
    if not zip_path.exists():
        raise FileNotFoundError(f"Kaggle zip not found at: {zip_path}")

    if db_path.exists():
        db_path.unlink()

    with zipfile.ZipFile(zip_path, "r") as zf, sqlite3.connect(db_path) as conn:
        csv_members = [m for m in zf.namelist() if m.endswith(".csv")]
        print(f"Found {len(csv_members)} CSV files in {zip_path.name}...")

        for member in csv_members:
            base_name = Path(member).name
            table_name = TABLE_NAME_MAP.get(base_name, Path(base_name).stem)
            with zf.open(member) as f:
                df = pd.read_csv(f)
            df.to_sql(table_name, conn, if_exists="replace", index=False)
            print(f"  ✓ Loaded `{table_name}` ({len(df):,} rows, {len(df.columns)} cols)")

        for idx_sql in INDEX_STATEMENTS:
            conn.execute(idx_sql)
        conn.commit()

    print(f"\n✅ Olist SQLite database ready at: {db_path}")


if __name__ == "__main__":
    build_olist_sqlite()