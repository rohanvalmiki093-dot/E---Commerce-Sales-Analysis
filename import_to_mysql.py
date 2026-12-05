import pandas as pd
from sqlalchemy import create_engine
import os
import glob

# MySQL connection
username = "root"
password = "YOUR_MYSQL_PASSWORD"
host = "localhost"
database = "olist_ecommerce_analytics"

engine = create_engine(
    f"mysql+pymysql://{username}:{password}@{host}/{database}"
)

# CSV folder
DATA_PATH = "Data"

# Import all CSV files
for file in glob.glob(os.path.join(DATA_PATH, "*.csv")):

    df = pd.read_csv(file)

    table_name = os.path.basename(file).replace(".csv", "")

    df.to_sql(
        table_name,
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=1000
    )

    print(f"Imported: {table_name}")

print("ALL DATASETS IMPORTED SUCCESSFULLY!")

import pandas as pd
from sqlalchemy import create_engine
import os
import glob

# MySQL connection
username = "root"
password = "YOUR_MYSQL_PASSWORD"
host = "localhost"
database = "olist_ecommerce_analytics"

engine = create_engine(
    f"mysql+pymysql://{username}:{password}@{host}/{database}"
)

# CSV folder
DATA_PATH = "Data"

# Import all CSV files
for file in glob.glob(os.path.join(DATA_PATH, "*.csv")):

    df = pd.read_csv(file)

    table_name = os.path.basename(file).replace(".csv", "")

    df.to_sql(
        table_name,
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=1000
    )

    print(f"Imported: {table_name}")

print("ALL DATASETS IMPORTED SUCCESSFULLY!")


username = "root"
password = "Rohan@12345"
host = "localhost"
database = "olist_ecommerce_analytics"

engine = create_engine(
    f"mysql+pymysql://{username}:{password}@{host}/{database}"
)