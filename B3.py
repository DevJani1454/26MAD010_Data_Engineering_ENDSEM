import numpy as np

score = np.array([
    [56, 78, 90],
    [45, 88, 67],
    [90, 92, 85],
    [33, 40, 58]
])

# i) Average marks and indices of students with average >= 70
averages = np.mean(score, axis=1)
indices = np.where(averages >= 70)[0]

# ii) Add 5 bonus marks to the first subject, capped at 100
new_first_column = np.minimum(score[:, 0] + 5, 100)

# iii) Highest mark in each subject
highest_marks = np.max(score, axis=0)

print("Averages:", np.round(averages, 2))
print("Indices with average >= 70:", indices)
print("New first column:", new_first_column)
print("Highest mark in each subject:", highest_marks)


#Output
# (base) PS D:\MTech\Sem1\DE\End-Sem> & 'C:\Users\devjj\AppData\Local\Programs\Python\Python310\python.exe' 'd:\MTech\Sem1\DE\End-Sem\B3.py'
# Averages: [74.67 66.67 89.   43.67]
# Indices with average >= 70: [0 2]
# New first column: [61 50 95 38]
# Highest mark in each subject: [90 92 90]