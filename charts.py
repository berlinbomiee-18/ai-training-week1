import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("employees.csv")

# 1. Bar chart: average salary per department
avg = df.groupby("department")["salary"].mean()
plt.figure(figsize=(8, 5))
bars = plt.bar(avg.index, avg.values)
plt.bar_label(bars, fmt="%.0f")
plt.title("Average Salary per Department")
plt.xlabel("Department")
plt.ylabel("Average Salary")
plt.savefig("bar_chart.png")
plt.close()

# 2. Histogram: salaries with 5 bins
plt.figure(figsize=(8, 5))
plt.hist(df["salary"], bins=5, edgecolor="black")
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.savefig("histogram.png")
plt.close()

# 3. Scatter plot: id vs salary, coloured by department
plt.figure(figsize=(8, 5))
for dept, group in df.groupby("department"):
    plt.scatter(group["id"], group["salary"], label=dept)
plt.title("Employee ID vs Salary")
plt.xlabel("Employee ID")
plt.ylabel("Salary")
plt.legend()
plt.savefig("scatter_plot.png")
plt.close()

# 4. Line chart: monthly sales with markers
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [12, 15, 14, 18, 22, 25]
plt.figure(figsize=(8, 5))
plt.plot(months, sales, marker="o", label="Sales")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)
plt.savefig("line_chart.png")
plt.close()

# Bonus: all four on one figure
fig, axs = plt.subplots(2, 2, figsize=(12, 9))

b = axs[0, 0].bar(avg.index, avg.values)
axs[0, 0].bar_label(b, fmt="%.0f")
axs[0, 0].set_title("Average Salary per Department")

axs[0, 1].hist(df["salary"], bins=5, edgecolor="black")
axs[0, 1].set_title("Salary Distribution")

for dept, group in df.groupby("department"):
    axs[1, 0].scatter(group["id"], group["salary"], label=dept)
axs[1, 0].set_title("ID vs Salary")
axs[1, 0].legend()

axs[1, 1].plot(months, sales, marker="o")
axs[1, 1].set_title("Monthly Sales")

plt.tight_layout()
plt.savefig("all_charts.png")
plt.close()