import calendar

import numpy as np
import pandas as pd


gym = pd.DataFrame({
    "member": ["Riya", "Aman", "Kunal", "Sana", "Dev", "Isha", "Neel", "Tara"],
    "plan": ["Gold", "Silver", "Gold", "Silver", "Platinum", "Gold", "Silver", "Platinum"],
    "fees": [3000, 1500, 3000, 1500, 5000, 3000, 1500, 5000],
    "visits": [22, 10, np.nan, 15, 28, np.nan, 8, 25],
    "join_date": [
        "2026-07-05", "2026-07-18", "2026-08-02", "2026-08-20",
        "2026-09-01", "2026-09-15", "2026-10-03", "2026-10-21",
    ],
    "age": [24, 31, 28, 22, 35, 27, 40, 30],
})

# (a) Clean plan names.
gym["plan"] = gym["plan"].str.strip().str.title()

# (b) Fill missing visits with the median within each plan.
missing_members = gym.loc[gym["visits"].isna(), "member"].tolist()
plan_medians = gym.groupby("plan")["visits"].transform("median")
gym["visits"] = gym["visits"].fillna(plan_medians)

# (c) Convert dates and calculate membership duration through 1 Dec 2026.
gym["join_date"] = pd.to_datetime(gym["join_date"])
gym["join_month"] = gym["join_date"].dt.month_name()
gym["days_member"] = (pd.Timestamp("2026-12-01") - gym["join_date"]).dt.days

# (d) Calculate fee per visit and summarize each plan.
gym["fee_per_visit"] = (gym["fees"] / gym["visits"]).round(2)
plan_summary = (
    gym.groupby("plan")
    .agg(
        members=("member", "count"),
        avg_visits=("visits", "mean"),
        total_fee=("fees", "sum"),
    )
    .sort_values("total_fee", ascending=False)
)

# (e) Count members by join month and plan, keeping months chronological.
gym["join_month"] = pd.Categorical(
    gym["join_month"],
    categories=list(calendar.month_name)[1:],
    ordered=True,
)
member_pivot = pd.pivot_table(
    gym,
    index="join_month",
    columns="plan",
    values="member",
    aggfunc="count",
    fill_value=0,
    observed=True,
)

print("Members whose visits were filled:", ", ".join(missing_members))
print("Plan median used for each:", gym.loc[gym["member"].isin(missing_members), ["member", "visits"]].to_string(index=False))
print("\nGym data with derived columns:")
print(gym.to_string(index=False))
print("\nPlan summary:")
print(plan_summary.to_string())
print("\nMember pivot by join month and plan:")
print(member_pivot.to_string())
