import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("bakery_data.csv")
df["fixed_cost"] = df["labor"] + df["overhead"]
df["variable_cost_per_unit"] = (df["material"] / df["units"]).round(2)
df["margin_per_unit"] = (df["price"] - df["variable_cost_per_unit"]).round(2)
df["break_even_units"] = (df["fixed_cost"] / df["margin_per_unit"]).round(0)
print(df[["product", "units", "break_even_units"]])

df.plot(x="product", y=["units", "break_even_units"], kind="bar")
plt.title("Units Sold vs Break-even Units (Sample Data)")
plt.xlabel("Product")
plt.ylabel("Units")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
