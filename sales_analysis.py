import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Sales": [50000, 65000, 45000, 70000, 60000]
}

df = pd.DataFrame(data)

print(df)

highest_sales = df[df["Sales"] == df["Sales"].max()]

print("Highest Sales Month:")
print(highest_sales)

lowest_sales = df[df["Sales"] == df["Sales"].min()]

print("Lowest Sales Month:")
print(lowest_sales)

average_sales = df["Sales"].mean()

print("Average Sales:", average_sales)

plt.bar(df["Month"],df["Sales"])

plt.xlabel("Month")
plt.ylabel("Sales")
plt.title("Monthly Sales Dashboard")

plt.show()

df.to_csv("sales_report.csv", index=False)

print("Sales Report Saved")

print("Business Insights:")

print("Highest Sales Month:",highest_sales["Month"].values[0])

print("Lowest Sales Month:",lowest_sales["Month"].values[0])