import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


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

gym["plan"] = gym["plan"].str.strip().str.title()

sns.scatterplot(
    data=gym.dropna(subset=["visits"]),
    x="age",
    y="visits",
    hue="plan",
)
plt.title("Gym Members: Age vs Visits")
plt.xlabel("Age")
plt.ylabel("Visits")
plt.tight_layout()
plt.show()
