import pandas as pd
import matplotlib.pyplot as plt

data = {
    "product": ["Bread", "Cake", "Cookies", "Muffins"],
    "units": [1200, 300, 2000, 800],
    "material": [1800, 1500, 1600, 1200],
    "labor": [1200, 1050, 800, 640],
    "overhead": [600, 450, 400, 320],
    "price": [4.50, 12.00, 2.00, 3.50],
}
df = pd.DataFrame(data)
df["total_cost"] = df["material"] + df["labor"] + df["overhead"]
df["unit_cost"] = (df["total_cost"] / df["units"]).round(2)
df["profit_per_unit"] = (df["price"] - df["unit_cost"]).round(2)
df["total_profit"] = (df["profit_per_unit"] * df["units"]).round(2)
print(df)

df.plot(x="product", y="total_profit", kind="bar", legend=False)
plt.title("Total Profit by Product (Sample Data)")
plt.xlabel("Product")
plt.ylabel("Total Profit ($)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
