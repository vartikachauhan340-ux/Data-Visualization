import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create Charts folder automatically
os.makedirs("Charts", exist_ok=True)

# Load Dataset
df = pd.read_excel("Dataset for Data Analytics (3).xlsx")

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Display first 5 rows
print(df.head())

# -----------------------------
# 1. Top Products by Sales
# -----------------------------
product_sales = df.groupby("Product")["TotalPrice"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 5))
product_sales.plot(kind="bar")
plt.title("Top Products by Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Charts/top_products_sales.png")
plt.show()

# -----------------------------
# 2. Payment Method Distribution
# -----------------------------
plt.figure(figsize=(7, 7))
df["PaymentMethod"].value_counts().plot(
    kind="pie",
    autopct="%1.1f%%"
)
plt.title("Payment Method Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("Charts/payment_method_distribution.png")
plt.show()

# -----------------------------
# 3. Order Status Distribution
# -----------------------------
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="OrderStatus")
plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Count")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("Charts/order_status_distribution.png")
plt.show()

# -----------------------------
# 4. Monthly Sales Trend
# -----------------------------
df["Month"] = df["Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["TotalPrice"].sum()

plt.figure(figsize=(12, 5))
monthly_sales.plot(marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig("Charts/monthly_sales_trend.png")
plt.show()

# -----------------------------
# 5. Referral Source Analysis
# -----------------------------
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="ReferralSource")
plt.title("Referral Source Analysis")
plt.xlabel("Referral Source")
plt.ylabel("Count")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("Charts/referral_sources.png")
plt.show()

print("\nAll charts have been saved successfully in the 'Charts' folder.")