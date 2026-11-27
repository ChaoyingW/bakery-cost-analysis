# bakery-cost-analysis

Unit cost and profit analysis with pandas.

**Note: the data in this project is made-up sample data for practice, not from a real bakery.**

## What It Does

- Calculates total cost and cost per unit for four products (material + labor + overhead)
- Calculates profit per unit and total profit
- Draws a bar chart of total profit

## Result

![Total profit by product](total_profit.png)

Cake has the highest profit per unit, but Bread earns the most in total because it sells in much larger quantities.

## How to Run

1. Install pandas and matplotlib.
2. Run `Lesson_19_unit_cost.py`.

## What I Practiced

- Building a table with pandas DataFrame
- Adding calculated columns
- Drawing bar charts with matplotlib

## Break-even Analysis

![Units sold vs break-even units](break_even.png)

Every product sells well above its break-even point, so all four make a profit. Cake has the smallest safety margin.

## Files

- `Lesson_19_unit_cost.py`: unit cost and profit with data written in the code
- `Lesson_20_read_csv.py`: the same analysis, reading data from `bakery_data.csv`
- `Lesson_21_break_even.py`: calculates break-even units for each product and draws a comparison chart
- `bakery_data.csv`: made-up sample data
  
