
# ============================================================
#  BioSkillz CodeStart - Python Foundations | Batch 01
#  TASK 07: NumPy & pandas (Session 07)
# ============================================================
#
#  Name            : Muhammad Tanveer
#  GitHub username : libra-mtanveer316
#  Date            : 11 December 2026
#
#  File name       : muhammad_tanveer_task_07.py
#  Keep students.csv in the SAME folder as this file.
# ============================================================

import numpy as np
import pandas as pd

# ############################################################
#  PART A: SESSION EXERCISES
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------
# 1) print(np.array([1, 2, 3]) * 2)
#    My prediction: [2 4 6]  (NumPy multiplies every element)
#
# 2) print([1, 2, 3] * 2)
#    My prediction: [1, 2, 3, 1, 2, 3]  (a plain list repeats)
#
# 3) a = np.array([4, 8, 6]); print(a.mean())
#    My prediction: 6.0
#
# 4) a = np.array([5, 12, 8]); print(a[a > 6])
#    My prediction: [12  8]
#
# 5) df = pd.read_csv("students.csv"); print(df.shape)
#    My prediction: (6, 5)  (6 rows, 5 columns)
#
# 6) print(df["python"].max())
#    My prediction: 95  (Sara's mark)

print("--- Exercise 1 (check) ---")
print(np.array([1, 2, 3]) * 2)
print([1, 2, 3] * 2)
a = np.array([4, 8, 6])
print(a.mean())
a = np.array([5, 12, 8])
print(a[a > 6])
df = pd.read_csv("students.csv")
print(df.shape)
print(df["python"].max())


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
print("\n--- Exercise 2 (fixed) ---")
df = pd.read_csv("students.csv")
print(df.head())  # Bug 1: df.head needs () - without it, it prints the method, no error

print(df["python"].mean())  # Bug 2: column name is lowercase "python", not "Python"

# Bug 3: "and" does not work on columns; use & with brackets around each condition
top = df[(df["python"] >= 80) & (df["group"] == "B")]
# Bug 4: it is False (capital F), not false
ranked = df.sort_values("python", ascending=False)
print(top)
print(ranked)


# ------------------------------------------------------------
# Exercise 3: Attendance check
# ------------------------------------------------------------
print("\n--- Exercise 3 ---")
df = pd.read_csv("students.csv")

# 1. Average attendance, 2 decimals
print("Average attendance:", round(df["attendance"].mean(), 2))

# 2. Students with attendance below 80
print(df[df["attendance"] < 80][["name", "attendance"]])

# 3. New column "passed"
df["passed"] = df["python"] >= 50

# 4. Save everything
df.to_csv("results.csv", index=False)
print("Saved results.csv")

# Bonus: average attendance of each group
print(df.groupby("group")["attendance"].mean())


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: NumPy marks
# ------------------------------------------------------------
print("\n--- Task 1 ---")
marks = np.array([72, 95, 64, 88, 45, 81, 77, 90])

print("Mean:", marks.mean(), " Max:", marks.max(), " Min:", marks.min())
print("Above mean:", marks[marks > marks.mean()])
print("80 or more:", (marks >= 80).sum())
print("With bonus:", marks + 5)


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------
# 1) print(np.array([10, 20, 30]) + np.array([1, 2, 3]))
#    My prediction: [11 22 33]  (added element by element)
#
# 2) a = np.array([4, 7, 9, 2]); print(a[a % 2 == 0])
#    My prediction: [4 2]  (only the even numbers)
#
# 3) print(np.arange(1, 6))
#    My prediction: [1 2 3 4 5]  (stop value 6 is not included)
#
# 4) df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]}); print(df.shape)
#    My prediction: (3, 2)
#
# 5) print(df["y"].sum())
#    My prediction: 15
#
# 6) print(len(df[df["x"] > 1]))
#    My prediction: 2  (x = 2 and x = 3)

print("\n--- Task 2 (check) ---")
print(np.array([10, 20, 30]) + np.array([1, 2, 3]))
a = np.array([4, 7, 9, 2])
print(a[a % 2 == 0])
print(np.arange(1, 6))
small = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
print(small.shape)
print(small["y"].sum())
print(len(small[small["x"] > 1]))


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
print("\n--- Task 3 (fixed) ---")
df = pd.read_csv("students.csv")
print(df.shape)  # Bug 1: shape is an attribute, not a function - no ()

avg = df["python"].mean()  # Bug 2: mean needs () to actually run
print("Average:", avg)

# Bug 3: & is evaluated before > and <, so each condition needs its own brackets
good = df[(df["attendance"] > 80) & (df["python"] > 60)]
good.to_csv("good.csv", index=False)  # Bug 4: False needs a capital F


# ------------------------------------------------------------
# Task 4: Analyse students.csv
# ------------------------------------------------------------
print("\n--- Task 4 ---")
df = pd.read_csv("students.csv")


# get_grade() from Task 06 (re-written here so this file runs on its own;
# replace with your own version if it was different)
def get_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


# 1. Rows and columns, first 3 rows
print(df.shape)
print(df.head(3))

# 2. Topper in python
topper = df.loc[df["python"].idxmax()]
print("Topper:", topper["name"], topper["python"])

# 3. Averages of python and biology
print("Python average:", df["python"].mean())
print("Biology average:", df["biology"].mean())

# 4. Missing values in each column
print(df.isnull().sum())

# 5. Average python mark of each group
print(df.groupby("group")["python"].mean())

# 6. Grade column using apply
df["grade"] = df["python"].apply(get_grade)

# 7. Sort by python (highest first) and save to Excel
df = df.sort_values("python", ascending=False)
df.to_excel("class_report.xlsx", index=False)
print("Saved class_report.xlsx")


# ------------------------------------------------------------
# Task 5: Your field (lab readings)
# ------------------------------------------------------------
print("\n--- Task 5 ---")
lab = pd.DataFrame({
    "sample": ["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8"],
    "site": ["River", "River", "Lake", "Lake", "Well", "Well", "River", "Lake"],
    "temperature": [22.5, 23.1, 19.8, 20.4, 17.2, 16.9, 24.0, 20.1],
    "pH": [7.2, 7.4, 6.8, 6.9, 7.8, 7.6, 7.1, 6.7],
})

# Step 1: first rows and summary statistics (count, mean, min, max...)
print(lab.head())
print(lab.describe())

# Step 2: filter with one condition - samples that are acidic (pH below 7)
print(lab[lab["pH"] < 7])

# Step 3: sort by temperature, warmest first
sorted_lab = lab.sort_values("temperature", ascending=False)
print(sorted_lab)

# Step 4: groupby - average temperature and pH for each site
site_avg = lab.groupby("site")[["temperature", "pH"]].mean()
print(site_avg)

# Step 5: save the grouped result to a CSV file
site_avg.to_csv("lab_site_averages.csv")
print("Saved lab_site_averages.csv")
