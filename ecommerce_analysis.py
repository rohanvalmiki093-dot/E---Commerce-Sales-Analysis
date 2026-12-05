
import pandas as pd
import numpy as np
import os

# Project data folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "Data")

# Import all datasets
customers = pd.read_csv(os.path.join(DATA_PATH, "olist_customers_dataset.csv"))
orders = pd.read_csv(os.path.join(DATA_PATH, "olist_orders_dataset.csv"))
order_items = pd.read_csv(os.path.join(DATA_PATH, "olist_order_items_dataset.csv"))
payments = pd.read_csv(os.path.join(DATA_PATH, "olist_order_payments_dataset.csv"))
reviews = pd.read_csv(os.path.join(DATA_PATH, "olist_order_reviews_dataset.csv"))
products = pd.read_csv(os.path.join(DATA_PATH, "olist_products_dataset.csv"))
sellers = pd.read_csv(os.path.join(DATA_PATH, "olist_sellers_dataset.csv"))
geolocation = pd.read_csv(os.path.join(DATA_PATH, "olist_geolocation_dataset.csv"))
category_translation = pd.read_csv(os.path.join(DATA_PATH, "product_category_name_translation.csv"))

# Display dataset information
datasets = {
    "Customers": customers,
    "Orders": orders,
    "Order Items": order_items,
    "Payments": payments,
    "Reviews": reviews,
    "Products": products,
    "Sellers": sellers,
    "Geolocation": geolocation,
    "Category Translation": category_translation
}

for name, df in datasets.items():
    print(f"\n{name}")
    print("Rows and Columns:", df.shape)
    print("Missing Values:", df.isnull().sum().sum())

print("\nAll 9 datasets imported successfully!")


# STEP 2: DATA QUALITY ANALYSIS

print("\n========== DATA QUALITY REPORT ==========")

for name, df in datasets.items():

    print(f"\nDataset: {name}")

    # Check duplicate rows
    print("Duplicate Rows:", df.duplicated().sum())

    # Check missing values
    print("Missing Values:")
    print(df.isnull().sum())

    # Check data types
    print("\nData Types:")
    print(df.dtypes)

print("\nData Quality Analysis Completed!")










