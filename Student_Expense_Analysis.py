#student expenses analysis
import pandas as pd

#imported data in python
from pathlib import Path

# Keep student_expenses.csv in the same folder as this script.
csv_path = Path("student_expenses.csv")
if not csv_path.exists():
    raise FileNotFoundError(
        "student_expenses.csv was not found. Place the CSV in the same folder as this script."
    )

df = pd.read_csv(csv_path)
print(df.head())
print(df.info())


#cleaning data
print(df.isnull().sum())

df=df.drop_duplicates()

# performing statistics
print(df["Amount"].mean())
print()
print(df["Amount"].median())
print()
print(df["Amount"].max())
print()
print(df["Amount"].min())

#visualzation of data

import matplotlib.pyplot as plt

spending = df.groupby("Category")["Amount"].sum()

spending.plot(kind="bar")
plt.title("Expenses by Category")
plt.xlabel("Category")
plt.ylabel("Amount in Rupees")
plt.xticks(rotation=45,
           ha="right")
plt.tight_layout()
plt.show()

#calculating total expenses

total_expense=df["Amount"].sum()

category_percentage=(spending/total_expense)*100
print(category_percentage)

#visualization of expense category
category_percentage.plot(
    kind="pie",
    autopct="%1.1f%%",
    figsize=(7,7)
    )
plt.title("percentage of expenses by Category")
plt.ylabel("")
plt.show()

#expense over different time
df["Date"]=pd.to_datetime(df["Date"],
                          dayfirst=True)
daily_expense=df.groupby("Date")["Amount"].sum()
print(daily_expense)

#line chart for expense on different date

daily_expense.plot(kind="line",
                   figsize=(10,5),
                   marker="o"
                   )
plt.title("Daily Expense trend")
plt.xlabel("date")
plt.ylabel("Expense")
plt.grid()
plt.show()

#monthly expense trend line

monthly_expense=(df.groupby(df["Date"].dt.to_period("M"))["Amount"].sum())
print(monthly_expense)

monthly_expense.plot(kind="bar")
plt.title("month Expense Analysis")
plt.xlabel("Month")
plt.ylabel("Total Expense(₹)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

#highest_category expense
highest_category = spending.idxmax()

highest_amount = spending.max()

print("Highest Spending Category:", highest_category)

print("Total Amount:", highest_amount)

# for lowest category expense

lowest_category = spending.idxmin()

lowest_amount = spending.min()

print("Lowest Spending Category:", lowest_category)

print("Total Amount:", lowest_amount)


#--------------------X-X-X-------------------------
