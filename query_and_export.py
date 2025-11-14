import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect('ecom.db')

# SQL query to join customers, orders, order_items, and products
query = """
SELECT 
    o.order_id,
    c.name AS customer_name,
    o.order_date,
    o.total_amount,
    SUM(oi.quantity) AS total_items,
    COUNT(DISTINCT oi.product_id) AS distinct_products,
    (SELECT p.name 
     FROM order_items oi2 
     JOIN products p ON oi2.product_id = p.product_id 
     WHERE oi2.order_id = o.order_id 
     ORDER BY oi2.quantity * oi2.unit_price DESC 
     LIMIT 1) AS top_product_name
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY o.order_id, c.name, o.order_date, o.total_amount
ORDER BY o.total_amount DESC
LIMIT 50
"""

# Execute query and load into DataFrame
print("Executing query...")
df = pd.read_sql_query(query, conn)

# Write to CSV
df.to_csv('top_50_orders.csv', index=False)
print(f"Exported {len(df)} rows to top_50_orders.csv")

conn.close()
print("Query and export complete!")

