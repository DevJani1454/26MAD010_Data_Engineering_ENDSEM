from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


gym = pd.DataFrame({
    "member": ["Riya", "Aman", "Kunal", "Sana", "Dev", "Isha", "Neel", "Tara"],
    "plan": ["Gold", "Silver", "Gold", "Silver", "Platinum", "Gold", "Silver", "Platinum"],
    "fees": [3000, 1500, 3000, 1500, 5000, 3000, 1500, 5000],
    "visits": [22, 10, np.nan, 15, 28, np.nan, 8, 25],
    "age": [24, 31, 28, 22, 35, 27, 40, 30],
})

# Use the cleaned plan names and plan-wise median visit imputation from C2.
gym["plan"] = gym["plan"].str.strip().str.title()
gym["visits"] = gym["visits"].fillna(
    gym.groupby("plan")["visits"].transform("median")
)

plan_summary = gym.groupby("plan").agg(
    total_fee=("fees", "sum"),
    avg_visits=("visits", "mean"),
)
plan_order = plan_summary["total_fee"].sort_values(ascending=False).index.tolist()

fig, axes = plt.subplots(2, 2, figsize=(12, 9))

fee_by_plan = plan_summary.loc[plan_order, "total_fee"]
axes[0, 0].bar(fee_by_plan.index, fee_by_plan.values)
axes[0, 0].set_title("Total Fee per Plan")
axes[0, 0].set_xlabel("Plan")
axes[0, 0].set_ylabel("Total fee")

sns.histplot(data=gym, x="age", bins=5, ax=axes[0, 1])
axes[0, 1].set_title("Member Age Distribution")
axes[0, 1].set_xlabel("Age")
axes[0, 1].set_ylabel("Number of members")

sns.scatterplot(
    data=gym,
    x="age",
    y="visits",
    hue="plan",
    ax=axes[1, 0],
)
axes[1, 0].set_title("Age vs Visits by Plan")
axes[1, 0].set_xlabel("Age")
axes[1, 0].set_ylabel("Visits")

sns.boxplot(
    data=gym,
    x="plan",
    y="visits",
    order=plan_order,
    ax=axes[1, 1],
)
axes[1, 1].set_title("Visits per Plan")
axes[1, 1].set_xlabel("Plan")
axes[1, 1].set_ylabel("Visits")

fig.tight_layout()
output_file = Path(__file__).with_name("gym_report.png")
fig.savefig(output_file)
print(f"Saved visualization to {output_file}")
print("\nPlan summary:")
print(plan_summary.loc[plan_order].to_string())

highest_fee_plan = plan_summary["total_fee"].idxmax()
highest_visits_plan = plan_summary["avg_visits"].idxmax()
print(
    f"\nHighest total fee: {highest_fee_plan} "
    f"({plan_summary.loc[highest_fee_plan, 'total_fee']})"
)
print(
    f"Highest average visits: {highest_visits_plan} "
    f"({plan_summary.loc[highest_visits_plan, 'avg_visits']:.2f})"
)
