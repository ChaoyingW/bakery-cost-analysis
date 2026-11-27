import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("bakery_data.csv")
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
