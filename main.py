
import pandas as pd

# Load dataset
df = pd.read_excel("dataset/Online Retail.xlsx")

print("ORIGINAL DATASET SHAPE:", df.shape)

# Step 1: Remove duplicate records
df = df.drop_duplicates()

# Step 2: Remove rows with missing descriptions
df = df.dropna(subset=["Description"])

# Step 3: Remove rows with missing CustomerID
df = df.dropna(subset=["CustomerID"])

# Step 4: Remove invalid quantities and prices
df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]

# Step 5: Create Revenue column
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Display cleaned dataset
print("\nCLEANED DATASET")
print(df.head())


# =====================================
# STEP 7: E-COMMERCE SALES ANALYSIS
# =====================================

# 1. Total Revenue
total_revenue = df["Revenue"].sum()

print("\nTOTAL REVENUE")
print(round(total_revenue, 2))


# 2. Top 10 Best-Selling Products
top_products = df.groupby("Description")["Quantity"].sum()
top_products = top_products.sort_values(ascending=False).head(10)

print("\nTOP 10 BEST-SELLING PRODUCTS")
print(top_products)


# 3. Top 10 Products by Revenue
product_revenue = df.groupby("Description")["Revenue"].sum()
product_revenue = product_revenue.sort_values(
    ascending=False
).head(10)

print("\nTOP 10 PRODUCTS BY REVENUE")
print(product_revenue)


# 4. Country-wise Revenue
country_sales = df.groupby("Country")["Revenue"].sum()
country_sales = country_sales.sort_values(
    ascending=False
).head(10)

print("\nTOP 10 COUNTRIES BY REVENUE")
print(country_sales)


# 5. Top 10 Customers
customer_sales = df.groupby("CustomerID")["Revenue"].sum()
customer_sales = customer_sales.sort_values(
    ascending=False
).head(10)

print("\nTOP 10 CUSTOMERS")
print(customer_sales)


# 6. Monthly Sales Analysis
df["Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Revenue"].sum()

print("\nMONTHLY SALES")
print(monthly_sales)


# 7. Average Order Value
invoice_revenue = df.groupby("InvoiceNo")["Revenue"].sum()

average_order_value = invoice_revenue.mean()

print("\nAVERAGE ORDER VALUE")
print(round(average_order_value, 2))


# Save cleaned dataset
df.to_csv("output/cleaned_retail_data.csv", index=False)

print("\nSALES ANALYSIS COMPLETED SUCCESSFULLY!")


# Display final information
print("\nCLEANED DATASET SHAPE:", df.shape)

print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

print("\nDUPLICATES AFTER CLEANING")
print(df.duplicated().sum())

print("\nDATA CLEANING COMPLETED SUCCESSFULLY!")
import os
import matplotlib.pyplot as plt
import seaborn as sns

# Create output folder
os.makedirs("output", exist_ok=True)


import os
import matplotlib.pyplot as plt

os.makedirs("output", exist_ok=True)

# Top 10 Products by Revenue
plt.figure(figsize=(10, 6))

product_revenue.plot(kind="bar")

plt.title("Top 10 Products by Revenue")
plt.xlabel("Product Name")
plt.ylabel("Revenue")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()
plt.savefig("output/top_products.png")
plt.show()
# 2. Top 10 Countries by Revenue

plt.figure(figsize=(10, 6))

country_sales.plot(kind="bar", color="green")

plt.title("Top 10 Countries by Revenue")
plt.xlabel("Country")
plt.ylabel("Revenue")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("output/top_countries.png")
plt.show()
# 3. Monthly Sales Trend

plt.figure(figsize=(10, 6))

monthly_sales.plot(kind="line", marker="o", color="red")

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.grid(True)

plt.tight_layout()
plt.savefig("output/monthly_sales.png")
plt.show()
# 4. Top 10 Customers by Revenue

plt.figure(figsize=(10, 6))

customer_sales.plot(kind="bar", color="purple")

plt.title("Top 10 Customers by Revenue")
plt.xlabel("Customer ID")
plt.ylabel("Revenue")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("output/top_customers.png")
plt.show()
# 5. Top 10 Best-Selling Products

plt.figure(figsize=(10, 6))

top_products.plot(kind="bar", color="orange")

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Product Name")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=45, ha="right")

plt.tight_layout()
plt.savefig("output/best_selling_products.png")
plt.show()
# 6. Correlation Heatmap

plt.figure(figsize=(8, 6))

correlation = df[["Quantity", "UnitPrice", "Revenue"]].corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Between Sales Variables")
plt.tight_layout()
plt.savefig("output/correlation_heatmap.png")
plt.show()

