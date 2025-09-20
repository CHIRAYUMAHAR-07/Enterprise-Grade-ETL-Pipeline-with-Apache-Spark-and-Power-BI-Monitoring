
# Visualizations using pandas + matplotlib/seaborn
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Assuming cleaned_data.csv was exported from SQL
df = pd.read_csv("cleaned_data.csv", parse_dates=["InvoiceDate"])
df['Revenue'] = df['Quantity'] * df['UnitPrice']

# Total Revenue by Country
plt.figure(figsize=(12,6))
sns.barplot(x="Revenue", y="Country", data=df.groupby("Country")["Revenue"].sum().reset_index().sort_values("Revenue", ascending=False).head(10))
plt.title("Top 10 Countries by Revenue")
plt.tight_layout()
plt.show()

# Top 10 Products
plt.figure(figsize=(12,6))
top_products = df.groupby("Description")["Quantity"].sum().sort_values(ascending=False).head(10)
sns.barplot(x=top_products.values, y=top_products.index)
plt.title("Top 10 Products Sold")
plt.tight_layout()
plt.show()

# Daily Revenue Trend
daily_revenue = df.groupby(df["InvoiceDate"].dt.date)["Revenue"].sum()
plt.figure(figsize=(12,6))
daily_revenue.plot()
plt.title("Daily Revenue Trend")
plt.xlabel("Date")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
