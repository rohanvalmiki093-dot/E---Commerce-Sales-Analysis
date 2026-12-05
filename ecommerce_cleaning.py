
import pandas as pd
import os

# Folder paths
DATA_PATH = "Data"
CLEANED_PATH = "Cleaned_Data"

# Create cleaned data folder
os.makedirs(CLEANED_PATH, exist_ok=True)

# Dataset files
files = [
    "olist_customers_dataset.csv",
    "olist_geolocation_dataset.csv",
    "olist_order_items_dataset.csv",
    "olist_order_payments_dataset.csv",
    "olist_order_reviews_dataset.csv",
    "olist_orders_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "product_category_name_translation.csv"
]

# Clean each dataset
for file in files:

    input_path = os.path.join(DATA_PATH, file)

    df = pd.read_csv(input_path)

    original_rows = len(df)

    # Clean column names
    df.columns = df.columns.str.strip()

    # Remove duplicate records
    df = df.drop_duplicates()

    cleaned_rows = len(df)

    # Save cleaned dataset
    output_path = os.path.join(CLEANED_PATH, file)
    df.to_csv(output_path, index=False)

    print("\nDataset:", file)
    print("Original Rows:", original_rows)
    print("Cleaned Rows:", cleaned_rows)
    print("Duplicates Removed:", original_rows - cleaned_rows)

print("\nAll 9 datasets cleaned successfully!")


# STEP 2: Missing Value Analysis

print("\nMISSING VALUE ANALYSIS")

for file in files:

    file_path = os.path.join(CLEANED_PATH, file)

    df = pd.read_csv(file_path)

    print("\nDataset:", file)

    missing = df.isnull().sum()

    print(missing[missing > 0])

    print("Total Missing Values:", df.isnull().sum().sum())

print("\nMissing Value Analysis Completed!")


# Save complete missing value report

report = []

for file in files:
    file_path = os.path.join(CLEANED_PATH, file)
    df = pd.read_csv(file_path)

    report.append({
        "Dataset": file,
        "Total Rows": len(df),
        "Missing Values": df.isnull().sum().sum(),
        "Missing Columns": df.isnull().sum().gt(0).sum()
    })

report_df = pd.DataFrame(report)

report_df.to_csv(
    os.path.join(CLEANED_PATH, "missing_value_report.csv"),
    index=False
)

print("\nCOMPLETE MISSING VALUE REPORT")
print(report_df.to_string(index=False))



# STEP 3: Identify Missing Columns

datasets_to_check = [
    "olist_order_reviews_dataset.csv",
    "olist_orders_dataset.csv",
    "olist_products_dataset.csv"
]

for file in datasets_to_check:

    file_path = os.path.join(CLEANED_PATH, file)

    df = pd.read_csv(file_path)

    print("\nDataset:", file)
    print("-" * 40)

    missing = df.isnull().sum()

    print(missing[missing > 0])

    print("\nTotal Missing Values:",
          df.isnull().sum().sum())

print("\nMissing Column Analysis Completed!")

# ==================================
# STEP 4: HANDLE MISSING VALUES
# ==================================


# ==================================
# STEP 4: HANDLE MISSING VALUES
# ==================================

# Load products dataset
products_path = os.path.join(
    CLEANED_PATH,
    "olist_products_dataset.csv"
)

products = pd.read_csv(products_path)

# Fill missing numeric values with median
columns_to_fill = [
    "product_photos_qty",
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

for col in columns_to_fill:
    products[col] = products[col].fillna(
        products[col].median()
    )

# Save cleaned dataset separately
output_path = os.path.join(
    CLEANED_PATH,
    "olist_products_dataset_missing_handled.csv"
)

products.to_csv(output_path, index=False)

# Verify missing values
print("Remaining Missing Values:")
print(products[columns_to_fill].isnull().sum())

print("Products Missing Values Handled Successfully!")




# ==================================
# STEP 5: CLEAN ORDERS AND REVIEWS
# ==================================

# Clean Orders Dataset
orders_path = os.path.join(
    CLEANED_PATH, "olist_orders_dataset.csv"
)

orders = pd.read_csv(orders_path)

# Remove rows without order status
orders = orders.dropna(subset=["order_status"])

orders.to_csv(
    os.path.join(CLEANED_PATH, "olist_orders_dataset_missing_handled.csv"),
    index=False
)

# Clean Reviews Dataset
reviews_path = os.path.join(
    CLEANED_PATH, "olist_order_reviews_dataset.csv"
)

reviews = pd.read_csv(reviews_path)

# Fill missing review comments
reviews["review_comment_title"] = (
    reviews["review_comment_title"].fillna("No Comment")
)

reviews["review_comment_message"] = (
    reviews["review_comment_message"].fillna("No Comment")
)

reviews.to_csv(
    os.path.join(CLEANED_PATH, "olist_order_reviews_dataset_missing_handled.csv"),
    index=False
)

print("Orders and Reviews Cleaning Completed!")






# ==================================
# STEP 6: FINAL DATA VALIDATION
# ==================================

import glob

print("\nFINAL DATA VALIDATION")
print("=" * 45)

for file_path in glob.glob(
    os.path.join(CLEANED_PATH, "*.csv")
):
    df = pd.read_csv(file_path)

    print("\nDataset:", os.path.basename(file_path))
    print("Total Rows:", len(df))
    print("Total Columns:", len(df.columns))
    print("Duplicate Rows:", df.duplicated().sum())
    print("Missing Values:", df.isnull().sum().sum())

print("\nFINAL VALIDATION COMPLETED!")

print("\nFINAL VALIDATION COMPLETED!")
