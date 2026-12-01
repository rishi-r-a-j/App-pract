
import pandas as pd
import matplotlib.pyplot as plt

# 1. Create sales.csv file
data = """Month,Product,Category,Sales
Jan,Laptop,Electronics,125000
Jan,Phone,Electronics,90000
Feb,Laptop,Electronics,132000
Feb,Phone,Electronics,95000
Mar,Laptop,Electronics,145000
Mar,Phone,Electronics,102000
Apr,Laptop,Electronics,138000
Apr,Phone,Electronics,110000
May,Laptop,Electronics,158000
May,Phone,Electronics,115000
Jun,Laptop,Electronics,165000
Jun,Phone,Electronics,120000"""

with open("sales.csv", "w") as f:
    f.write(data)

# 2. Read CSV file
df = pd.read_csv("sales.csv")

# Display complete dataset
print("Sales Dataset:")
print(df)

# 3. Total and Average Sales
print("\nTotal Sales:", df["Sales"].sum())
print("Average Sales:", df["Sales"].mean())

# 4. Best Month
monthly_sales = df.groupby("Month")["Sales"].sum()

best_month = monthly_sales.idxmax()

print("\nMonthly Sales:")
print(monthly_sales)

print("Best Month:", best_month)
print("Highest Sales:", monthly_sales.max())

# 5. Total Sales Per Product
product_sales = df.groupby("Product")["Sales"].sum()

print("\nTotal Sales Per Product:")
print(product_sales)

# 6. Bar Chart - Product Sales
product_sales.plot(kind="bar", color="skyblue")
plt.title("Total Sales Per Product")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.show()

# 7. Line Chart - Monthly Sales
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid()
plt.show()

# 8. Pie Chart - Product Sales
product_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Product Sales Distribution")
plt.ylabel("")
plt.show()
