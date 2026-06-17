import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

def generate_data():
    output_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
    os.makedirs(output_dir, exist_ok=True)

    # 1. Create Product Master (20 products)
    categories = ['Water', 'Carbonated', 'Energy', 'Juice', 'Snacks']
    products = []
    for i in range(1, 21):
        cat = random.choice(categories)
        price = round(random.uniform(1.0, 5.0), 2)
        products.append({
            'product_id': f'PROD{i:03d}',
            'product_name': f'{cat} Product {i}',
            'category': cat,
            'price': price
        })
    df_products = pd.DataFrame(products)
    df_products.to_csv(os.path.join(output_dir, 'products.csv'), index=False)

    # 2. Create Stores (40 stores)
    regions = ['North', 'South', 'East', 'West']
    formats = ['Hypermarket', 'Supermarket', 'Convenience', 'Pharmacy']
    stores = []
    for i in range(1, 41):
        stores.append({
            'store_id': f'STR{i:03d}',
            'region': random.choice(regions),
            'format': random.choice(formats)
        })
    df_stores = pd.DataFrame(stores)
    df_stores.to_csv(os.path.join(output_dir, 'stores.csv'), index=False)

    # 3. Generate 24 Weeks of Data
    weeks = 24
    start_date = datetime(2023, 1, 1)
    
    sales_data = []
    inventory_data = []
    
    promotion_types = ['None', 'Price Cut', 'BOGO', 'Bundle', 'Display Feature']
    
    # Store previous week closing stock to use as next week opening stock
    # Dict key: (store_id, product_id)
    stock_state = {}

    # Initialize stock
    for store in stores:
        for prod in products:
            stock_state[(store['store_id'], prod['product_id'])] = random.randint(50, 200)

    for week in range(weeks):
        current_date = start_date + timedelta(weeks=week)
        week_str = current_date.strftime('%Y-%m-%d')
        
        for store in stores:
            for prod in products:
                store_id = store['store_id']
                prod_id = prod['product_id']
                price = prod['price']
                
                # Base units sold
                base_units = random.randint(10, 50)
                
                # 4 & 5. Add Promotions & Uplift
                is_promo = random.random() < 0.25 # 25% chance of promotion
                promo_type = random.choice(promotion_types[1:]) if is_promo else 'None'
                
                if promo_type != 'None':
                    uplift = random.uniform(1.3, 1.8)
                    units_sold = int(base_units * uplift)
                else:
                    units_sold = base_units
                
                # 6. Add Inventory
                opening_stock = stock_state[(store_id, prod_id)]
                # Receive some random inventory if stock is getting low, else maybe 0
                units_received = random.randint(20, 100) if opening_stock < 50 else random.randint(0, 20)
                
                # Calculate what we can actually sell based on stock
                available_stock = opening_stock + units_received
                actual_units_sold = min(units_sold, available_stock)
                
                closing_stock = available_stock - actual_units_sold
                
                # Stockout boolean
                stockout = closing_stock < 10
                
                # Revenue based on actual sold units
                revenue = round(actual_units_sold * price, 2)
                
                sales_data.append({
                    'week_date': week_str,
                    'store_id': store_id,
                    'product_id': prod_id,
                    'promotion_type': promo_type,
                    'units_sold': actual_units_sold,
                    'revenue': revenue
                })
                
                inventory_data.append({
                    'week_date': week_str,
                    'store_id': store_id,
                    'product_id': prod_id,
                    'opening_stock': opening_stock,
                    'units_received': units_received,
                    'units_sold': actual_units_sold,
                    'closing_stock': closing_stock,
                    'stockout': stockout
                })
                
                # Update stock state for next week
                stock_state[(store_id, prod_id)] = closing_stock

    df_sales = pd.DataFrame(sales_data)
    df_sales.to_csv(os.path.join(output_dir, 'sales_promotions.csv'), index=False)
    
    df_inventory = pd.DataFrame(inventory_data)
    df_inventory.to_csv(os.path.join(output_dir, 'inventory.csv'), index=False)
    
    print(f"Generated {len(df_products)} products, {len(df_stores)} stores.")
    print(f"Generated {len(df_sales)} sales and inventory records for {weeks} weeks.")
    print(f"Files saved in: {output_dir}")

if __name__ == "__main__":
    generate_data()
