import sqlite3
import pandas as pd
import os

# Remove existing database if it exists
if os.path.exists('ecom.db'):
    os.remove('ecom.db')
    print("Removed existing ecom.db")

# Create database connection
conn = sqlite3.connect('ecom.db')
print("Created ecom.db database")

# Read and ingest customers.csv
print("\nIngesting customers.csv...")
customers_df = pd.read_csv('customers.csv')
customers_df.to_sql('customers', conn, if_exists='replace', index=False,
                    dtype={'customer_id': 'INTEGER PRIMARY KEY',
                           'name': 'TEXT',
                           'email': 'TEXT',
                           'city': 'TEXT',
                           'signup_date': 'DATE'})
print(f"  Imported {len(customers_df)} customers")

# Read and ingest products.csv
print("\nIngesting products.csv...")
products_df = pd.read_csv('products.csv')
products_df.to_sql('products', conn, if_exists='replace', index=False,
                   dtype={'product_id': 'INTEGER PRIMARY KEY',
                          'name': 'TEXT',
                          'category': 'TEXT',
                          'price': 'REAL'})
print(f"  Imported {len(products_df)} products")

# Read and ingest orders.csv
print("\nIngesting orders.csv...")
orders_df = pd.read_csv('orders.csv')
orders_df.to_sql('orders', conn, if_exists='replace', index=False,
                 dtype={'order_id': 'INTEGER PRIMARY KEY',
                        'customer_id': 'INTEGER',
                        'order_date': 'DATE',
                        'total_amount': 'REAL'})
print(f"  Imported {len(orders_df)} orders")

# Read and ingest order_items.csv
print("\nIngesting order_items.csv...")
order_items_df = pd.read_csv('order_items.csv')
order_items_df.to_sql('order_items', conn, if_exists='replace', index=False,
                      dtype={'order_item_id': 'INTEGER PRIMARY KEY',
                             'order_id': 'INTEGER',
                             'product_id': 'INTEGER',
                             'quantity': 'INTEGER',
                             'unit_price': 'REAL'})
print(f"  Imported {len(order_items_df)} order items")

# Read and ingest shipments.csv
print("\nIngesting shipments.csv...")
shipments_df = pd.read_csv('shipments.csv')
shipments_df.to_sql('shipments', conn, if_exists='replace', index=False,
                    dtype={'shipment_id': 'INTEGER PRIMARY KEY',
                           'order_id': 'INTEGER',
                           'shipped_date': 'DATE',
                           'carrier': 'TEXT',
                           'tracking_number': 'TEXT'})
print(f"  Imported {len(shipments_df)} shipments")

# Print summary counts
print("\n" + "="*50)
print("SUMMARY COUNTS")
print("="*50)
cursor = conn.cursor()

tables = ['customers', 'products', 'orders', 'order_items', 'shipments']
for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]
    print(f"{table:15s}: {count:>6d} records")

conn.close()
print("\nDatabase ingestion complete!")

