from sqlalchemy import create_engine, Column, Integer, String, Float, Boolean, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker
import pandas as pd
import os

DATABASE_URL = "sqlite:///../data/fmcg.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class Product(Base):
    __tablename__ = "products"
    product_id = Column(String, primary_key=True, index=True)
    product_name = Column(String)
    category = Column(String)
    price = Column(Float)

class Store(Base):
    __tablename__ = "stores"
    store_id = Column(String, primary_key=True, index=True)
    region = Column(String)
    format = Column(String)

class SalesPromotion(Base):
    __tablename__ = "sales_promotions"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    week_date = Column(String)
    store_id = Column(String, ForeignKey("stores.store_id"))
    product_id = Column(String, ForeignKey("products.product_id"))
    promotion_type = Column(String)
    units_sold = Column(Integer)
    revenue = Column(Float)

class Inventory(Base):
    __tablename__ = "inventory"
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    week_date = Column(String)
    store_id = Column(String, ForeignKey("stores.store_id"))
    product_id = Column(String, ForeignKey("products.product_id"))
    opening_stock = Column(Integer)
    units_received = Column(Integer)
    units_sold = Column(Integer)
    closing_stock = Column(Integer)
    stockout = Column(Boolean)

def init_db():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    # Check if data already exists
    if db.query(Product).first():
        print("Database already initialized.")
        return

    data_dir = os.path.join(os.path.dirname(__file__), '..', 'data')
    
    # Load Products
    if os.path.exists(os.path.join(data_dir, 'products.csv')):
        df_prod = pd.read_csv(os.path.join(data_dir, 'products.csv'))
        df_prod.to_sql('products', con=engine, if_exists='append', index=False)
        
    # Load Stores
    if os.path.exists(os.path.join(data_dir, 'stores.csv')):
        df_stores = pd.read_csv(os.path.join(data_dir, 'stores.csv'))
        df_stores.to_sql('stores', con=engine, if_exists='append', index=False)
        
    # Load Sales Promotions
    if os.path.exists(os.path.join(data_dir, 'sales_promotions.csv')):
        df_sales = pd.read_csv(os.path.join(data_dir, 'sales_promotions.csv'))
        df_sales.to_sql('sales_promotions', con=engine, if_exists='append', index=False)
        
    # Load Inventory
    if os.path.exists(os.path.join(data_dir, 'inventory.csv')):
        df_inv = pd.read_csv(os.path.join(data_dir, 'inventory.csv'))
        df_inv.to_sql('inventory', con=engine, if_exists='append', index=False)
        
    print("Database initialization complete.")

if __name__ == "__main__":
    init_db()
