import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Base directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load data
df = pd.read_csv(os.path.join(BASE_DIR, "shipments.csv"))

df['Shipment_Date'] = pd.to_datetime(df['Shipment_Date'])
df['Delivery_Date'] = pd.to_datetime(df['Delivery_Date'])

# Calculate lead time
df['Lead_Time'] = (df['Delivery_Date'] - df['Shipment_Date']).dt.days

# Identify late deliveries
df['Late_Delivery'] = df['Lead_Time'] > df['Expected_Lead_Time']

# Save cleaned dataset
df.to_csv(os.path.join(BASE_DIR, "cleaned_lead_time_data.csv"), index=False)

# ---------- HISTOGRAM ----------
plt.figure()
sns.histplot(df['Lead_Time'], bins=8)
plt.title("Distribution of Lead Times")
plt.xlabel("Lead Time (Days)")
plt.ylabel("Frequency")
plt.savefig(os.path.join(BASE_DIR, "lead_time_histogram.png"))
plt.close()   # ❗ IMPORTANT (do NOT use plt.show())

# ---------- BOXPLOT ----------
plt.figure()
sns.boxplot(x='Supplier', y='Lead_Time', data=df)
plt.title("Lead Time by Supplier")
plt.xlabel("Supplier")
plt.ylabel("Lead Time (Days)")
plt.savefig(os.path.join(BASE_DIR, "lead_time_boxplot.png"))
plt.close()   # ❗ IMPORTANT

# ---------- SUPPLIER RANKING ----------
supplier_ranking = (
    df.groupby('Supplier')
      .agg(
          Avg_Lead_Time=('Lead_Time', 'mean'),
          Late_Delivery_Percentage=('Late_Delivery', 'mean')
      )
      .sort_values(by='Avg_Lead_Time')
)

supplier_ranking.to_csv(os.path.join(BASE_DIR, "supplier_ranking.csv"))

print("Files generated successfully!")
print("\nSupplier Ranking:\n")
print(supplier_ranking)
