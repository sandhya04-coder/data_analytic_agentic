import sqlite3

conn = sqlite3.connect("database/olist.sqlite")
indexes = [
    "CREATE INDEX IF NOT EXISTS idx_orders_order_id ON orders(order_id);",
    "CREATE INDEX IF NOT EXISTS idx_orders_customer_id ON orders(customer_id);",
    "CREATE INDEX IF NOT EXISTS idx_orders_purchase_ts ON orders(order_purchase_timestamp);",
    "CREATE INDEX IF NOT EXISTS idx_order_items_order_id ON order_items(order_id);",
    "CREATE INDEX IF NOT EXISTS idx_order_items_product_id ON order_items(product_id);",
    "CREATE INDEX IF NOT EXISTS idx_order_items_seller_id ON order_items(seller_id);",
    "CREATE INDEX IF NOT EXISTS idx_order_payments_order_id ON order_payments(order_id);",
    "CREATE INDEX IF NOT EXISTS idx_order_reviews_order_id ON order_reviews(order_id);",
    "CREATE INDEX IF NOT EXISTS idx_customers_customer_id ON customers(customer_id);",
    "CREATE INDEX IF NOT EXISTS idx_customers_state ON customers(customer_state);",
    "CREATE INDEX IF NOT EXISTS idx_sellers_seller_id ON sellers(seller_id);",
    "CREATE INDEX IF NOT EXISTS idx_products_product_id ON products(product_id);",
]
for idx_sql in indexes:
    conn.execute(idx_sql)
conn.commit()
conn.close()
print("All Olist indexes created!")