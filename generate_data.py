import csv
import random
from datetime import datetime, timedelta

# Set deterministic seed for reproducibility
random.seed(42)

# Generate customer data
def generate_customers():
    first_names = ['James', 'Mary', 'John', 'Patricia', 'Robert', 'Jennifer', 'Michael', 'Linda', 'William', 'Elizabeth',
                   'David', 'Barbara', 'Richard', 'Susan', 'Joseph', 'Jessica', 'Thomas', 'Sarah', 'Charles', 'Karen',
                   'Christopher', 'Nancy', 'Daniel', 'Lisa', 'Matthew', 'Betty', 'Anthony', 'Margaret', 'Mark', 'Sandra',
                   'Donald', 'Ashley', 'Steven', 'Kimberly', 'Paul', 'Emily', 'Andrew', 'Donna', 'Joshua', 'Michelle',
                   'Kenneth', 'Carol', 'Kevin', 'Amanda', 'Brian', 'Dorothy', 'George', 'Melissa', 'Timothy', 'Deborah']
    
    last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez',
                  'Hernandez', 'Lopez', 'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin', 'Lee',
                  'Thompson', 'White', 'Harris', 'Sanchez', 'Clark', 'Ramirez', 'Lewis', 'Robinson', 'Walker', 'Young',
                  'Allen', 'King', 'Wright', 'Scott', 'Torres', 'Nguyen', 'Hill', 'Flores', 'Green', 'Adams', 'Nelson',
                  'Baker', 'Hall', 'Rivera', 'Campbell', 'Mitchell', 'Carter', 'Roberts', 'Gomez', 'Phillips']
    
    cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia', 'San Antonio', 'San Diego',
              'Dallas', 'San Jose', 'Austin', 'Jacksonville', 'Fort Worth', 'Columbus', 'Charlotte', 'San Francisco',
              'Indianapolis', 'Seattle', 'Denver', 'Washington', 'Boston', 'El Paso', 'Nashville', 'Detroit', 'Oklahoma City',
              'Portland', 'Las Vegas', 'Memphis', 'Louisville', 'Baltimore', 'Milwaukee', 'Albuquerque', 'Tucson', 'Fresno',
              'Sacramento', 'Kansas City', 'Mesa', 'Atlanta', 'Omaha', 'Colorado Springs', 'Raleigh', 'Virginia Beach',
              'Miami', 'Oakland', 'Minneapolis', 'Tulsa', 'Cleveland', 'Wichita', 'Arlington', 'Tampa']
    
    customers = []
    for i in range(1, 101):
        customer_id = i
        first_name = random.choice(first_names)
        last_name = random.choice(last_names)
        name = f"{first_name} {last_name}"
        email = f"{first_name.lower()}.{last_name.lower()}@email.com"
        city = random.choice(cities)
        signup_date = (datetime.now() - timedelta(days=random.randint(0, 730))).strftime('%Y-%m-%d')
        customers.append([customer_id, name, email, city, signup_date])
    
    return customers

# Generate product data
def generate_products():
    categories = ['Electronics', 'Clothing', 'Home & Garden', 'Books', 'Sports', 'Toys', 'Beauty', 'Automotive', 'Food', 'Health']
    
    product_names = {
        'Electronics': ['Smartphone', 'Laptop', 'Tablet', 'Headphones', 'Smartwatch', 'Camera', 'Speaker', 'Monitor', 'Keyboard', 'Mouse'],
        'Clothing': ['T-Shirt', 'Jeans', 'Jacket', 'Dress', 'Shoes', 'Hat', 'Sweater', 'Shorts', 'Socks', 'Belt'],
        'Home & Garden': ['Lamp', 'Chair', 'Table', 'Plant', 'Tool', 'Cushion', 'Curtain', 'Rug', 'Vase', 'Frame'],
        'Books': ['Novel', 'Biography', 'Cookbook', 'Guide', 'Textbook', 'Comic', 'Dictionary', 'Atlas', 'Manual', 'Journal'],
        'Sports': ['Basketball', 'Tennis Racket', 'Yoga Mat', 'Dumbbells', 'Bicycle', 'Running Shoes', 'Golf Club', 'Helmet', 'Gloves', 'Water Bottle'],
        'Toys': ['Action Figure', 'Board Game', 'Puzzle', 'Doll', 'Car', 'Robot', 'Building Blocks', 'Stuffed Animal', 'Kite', 'Ball'],
        'Beauty': ['Lipstick', 'Shampoo', 'Perfume', 'Moisturizer', 'Sunscreen', 'Mascara', 'Nail Polish', 'Face Mask', 'Serum', 'Cleanser'],
        'Automotive': ['Tire', 'Battery', 'Oil Filter', 'Brake Pad', 'Air Freshener', 'Car Cover', 'Floor Mat', 'Phone Mount', 'Charger', 'Tool Kit'],
        'Food': ['Chocolate', 'Coffee', 'Tea', 'Snacks', 'Cereal', 'Pasta', 'Sauce', 'Spices', 'Honey', 'Nuts'],
        'Health': ['Vitamins', 'Protein Powder', 'Bandage', 'Thermometer', 'Scale', 'Massager', 'First Aid Kit', 'Supplements', 'Medicine', 'Cream']
    }
    
    products = []
    product_id = 1
    for category in categories:
        for name_base in product_names[category]:
            for variant in range(1, 6):  # 5 variants per product type
                name = f"{name_base} {variant}"
                price = round(random.uniform(10.0, 500.0), 2)
                products.append([product_id, name, category, price])
                product_id += 1
                if product_id > 50:
                    break
            if product_id > 50:
                break
        if product_id > 50:
            break
    
    return products

# Generate order data
def generate_orders(customers):
    orders = []
    order_id = 1
    for _ in range(500):
        customer_id = random.choice(range(1, 101))
        order_date = (datetime.now() - timedelta(days=random.randint(0, 365))).strftime('%Y-%m-%d')
        # Total amount will be calculated from order_items, but we'll generate a reasonable estimate
        total_amount = round(random.uniform(25.0, 1500.0), 2)
        orders.append([order_id, customer_id, order_date, total_amount])
        order_id += 1
    return orders

# Generate order items
def generate_order_items(orders, products):
    order_items = []
    order_item_id = 1
    
    for order in orders:
        order_id = order[0]
        num_items = random.randint(1, 5)
        items_added = []
        
        for _ in range(num_items):
            product_id = random.choice(range(1, 51))
            quantity = random.randint(1, 5)
            product = products[product_id - 1]
            unit_price = product[3]  # price
            items_added.append([order_item_id, order_id, product_id, quantity, unit_price])
            order_item_id += 1
        
        # Update order total_amount to reflect actual items
        order[3] = round(sum(item[3] * item[4] for item in items_added), 2)
        order_items.extend(items_added)
    
    return order_items

# Generate shipment data
def generate_shipments(orders):
    carriers = ['UPS', 'FedEx', 'USPS', 'DHL', 'Amazon Logistics']
    shipments = []
    shipment_id = 1
    
    # Ship ~90% of orders
    num_shipments = int(len(orders) * 0.9)
    shipped_orders = random.sample(orders, num_shipments)
    
    for order in shipped_orders:
        order_id = order[0]
        order_date = datetime.strptime(order[2], '%Y-%m-%d')
        # Ship 1-7 days after order
        shipped_date = (order_date + timedelta(days=random.randint(1, 7))).strftime('%Y-%m-%d')
        carrier = random.choice(carriers)
        tracking_number = f"{carrier[:2].upper()}{random.randint(100000000, 999999999)}"
        shipments.append([shipment_id, order_id, shipped_date, carrier, tracking_number])
        shipment_id += 1
    
    return shipments

# Write CSV files
def write_csv(filename, headers, data):
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(data)

# Main execution
if __name__ == '__main__':
    print("Generating synthetic e-commerce data...")
    
    customers = generate_customers()
    write_csv('customers.csv', ['customer_id', 'name', 'email', 'city', 'signup_date'], customers)
    print(f"Generated customers.csv with {len(customers)} records")
    
    products = generate_products()
    write_csv('products.csv', ['product_id', 'name', 'category', 'price'], products)
    print(f"Generated products.csv with {len(products)} records")
    
    orders = generate_orders(customers)
    
    order_items = generate_order_items(orders, products)
    write_csv('order_items.csv', ['order_item_id', 'order_id', 'product_id', 'quantity', 'unit_price'], order_items)
    print(f"Generated order_items.csv with {len(order_items)} records")
    
    # Write orders.csv after totals are calculated from order_items
    write_csv('orders.csv', ['order_id', 'customer_id', 'order_date', 'total_amount'], orders)
    print(f"Generated orders.csv with {len(orders)} records")
    
    shipments = generate_shipments(orders)
    write_csv('shipments.csv', ['shipment_id', 'order_id', 'shipped_date', 'carrier', 'tracking_number'], shipments)
    print(f"Generated shipments.csv with {len(shipments)} records")
    
    print("\nAll CSV files generated successfully!")

