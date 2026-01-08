import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"C:\Users\ediga\OneDrive\Desktop\SampleSuperstore.csv")
print(df.head())
# Basic information about dataset
print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())
print("\nMissing values:")
print(df.isnull().sum())

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

print(f"\nTotal Sales: ${total_sales:,.2f}")
print(f"Total Profit: ${total_profit:,.2f}")

sales_by_category = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
print("\nSales by Category:")
print(sales_by_category)

profit_by_region = df.groupby("Region")["Profit"].sum().sort_values(ascending=False)
print("\nProfit by Region:")
print(profit_by_region)

sales_by_category.to_csv("sales_by_category.csv")
profit_by_region.to_csv("profit_by_region.csv")



# Bar chart for Sales by Category
plt.figure(figsize=(8,5))
sns.barplot(x=sales_by_category.index, y=sales_by_category.values, palette="viridis")
plt.title("Sales by Category")
plt.ylabel("Total Sales ($)")
plt.xlabel("Category")
plt.tight_layout()
plt.savefig("sales_by_category.png")
plt.show()

# Pie chart for Profit by Region
plt.figure(figsize=(6,6))
plt.pie(profit_by_region.values, labels=profit_by_region.index, autopct='%1.1f%%', startangle=140)
plt.title("Profit Distribution by Region")
plt.savefig("profit_by_region.png")
plt.show()



