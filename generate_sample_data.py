"""Generates a deliberately messy raw sales dataset to demonstrate the cleaning pipeline."""
import pandas as pd
import numpy as np
import random

random.seed(42)
np.random.seed(42)

n = 300
regions = ["North", "south", "EAST", "West ", "north", "South", " East"]
categories = ["Electronics", "electronics", "Furniture", "FURNITURE", "Clothing", "clothing ", "Toys"]
reps = ["Alice Johnson", "bob smith", "Carla Diaz", "David   Lee", "alice johnson", "Eva Wong", None]

date_formats = ["%Y-%m-%d", "%d/%m/%Y", "%m-%d-%Y", "%d-%b-%Y"]

rows = []
for i in range(1, n + 1):
    order_id = f"ORD{1000+i}"
    date = pd.Timestamp("2025-01-01") + pd.Timedelta(days=random.randint(0, 365))
    date_str = date.strftime(random.choice(date_formats))

    region = random.choice(regions)
    category = random.choice(categories)
    rep = random.choice(reps)

    qty = random.randint(1, 20)
    price = round(random.uniform(5, 500), 2)

    # Inject missing values randomly
    if random.random() < 0.08:
        qty = None
    if random.random() < 0.06:
        price = None
    if random.random() < 0.05:
        region = None
    if random.random() < 0.04:
        category = None

    revenue = round(qty * price, 2) if qty is not None and price is not None else None

    rows.append({
        "OrderID": order_id,
        "OrderDate": date_str,
        "Region": region,
        "Category": category,
        "SalesRep": rep,
        "Quantity": qty,
        "UnitPrice": price,
        "Revenue": revenue,
    })

df = pd.DataFrame(rows)

# Inject duplicate rows (~5%)
dupes = df.sample(frac=0.05, random_state=1)
df = pd.concat([df, dupes], ignore_index=True)

# Inject a few fully-duplicated OrderIDs with conflicting data (dirty real-world case)
df.loc[df.sample(5, random_state=2).index, "OrderID"] = "ORD9999"

# Shuffle
df = df.sample(frac=1, random_state=3).reset_index(drop=True)

df.to_csv("data/raw_sales_data.csv", index=False)
print(f"Generated {len(df)} rows -> data/raw_sales_data.csv")
print(df.head(10))
