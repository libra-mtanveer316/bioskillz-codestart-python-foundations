
# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 06: Functions & Libraries (Session 06)
# ============================================================
#
#  Name            : Muhammad Tanveer
#  GitHub username : https://github.com/libra-mtanveer316
#  Date            : 8 December 2026
#
# ============================================================

import csv
import math

# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------

# 1)  def f(x):
#         return x * 2
#     print(f(4))
#     My prediction: 8
def f(x):
    return x * 2
print(f(4))

# 2)  def g():
#         print("Hi")
#     r = g()
#     print(r)
#     My prediction: Hi, then None (g prints but returns nothing)
def g():
    print("Hi")
r = g()
print(r)

# 3)  def h(a, b=10):
#         return a + b
#     print(h(5))
#     My prediction: 15
def h(a, b=10):
    return a + b
print(h(5))

# 4)  print(round(7.456, 1))
#     My prediction: 7.5
print(round(7.456, 1))

# 5)  import math
#     print(math.sqrt(49))
#     My prediction: 7.0  (sqrt always gives a float)
print(math.sqrt(49))

# 6)  for i, c in enumerate("ab"):
#         print(i, c)
#     My prediction: 0 a, then 1 b
for i, c in enumerate("ab"):
    print(i, c)

print("-" * 30)


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
def average(nums):                # Bug 1: the def line was missing its colon
    total = sum(nums)
    avg = total / len(nums)
    return avg                    # Bug 2: no return, so the function gave back None

result = average([72, 95])        # Bug 3: average() takes ONE list, not two separate numbers
print(f"Average: {result}")

import math                       # Bug 4: the module is called math, not maths
print(math.sqrt(16))

print("-" * 30)


# ------------------------------------------------------------
# Exercise 3: BMI calculator
# ------------------------------------------------------------
def calc_bmi(weight, height):
    """Return BMI from weight in kg and height in metres."""
    return weight / height ** 2


def bmi_category(bmi):
    """Return the BMI category as a string."""
    if bmi < 18.5:
        return "Underweight"
    elif bmi < 25:
        return "Normal"
    elif bmi < 30:
        return "Overweight"
    else:
        return "Obese"


weight = float(input("Weight (kg): "))
height = float(input("Height (m): "))

bmi = calc_bmi(weight, height)
category = bmi_category(bmi)
print(f"BMI: {round(bmi, 2)} ({category})")

print("-" * 30)


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Three functions
# ------------------------------------------------------------
def circle_area(r):
    """Return the area of a circle with radius r."""
    return math.pi * r ** 2


def is_even(n):
    """Return True if n is even, otherwise False."""
    return n % 2 == 0


def c_to_f(c):
    """Convert Celsius to Fahrenheit."""
    return c * 9 / 5 + 32


print(round(circle_area(3), 2))    # 28.27
print(round(circle_area(5), 2))    # 78.54
print(is_even(7))                  # False
print(is_even(10))                 # True
print(c_to_f(37))                  # 98.6
print(c_to_f(0))                   # 32.0

print("-" * 30)


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------

# 1)  def greet(name, greeting="Hello"):
#         return f"{greeting}, {name}!"
#     print(greet("Sara", "Salam"))
#     My prediction: Salam, Sara!
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"
print(greet("Sara", "Salam"))

# 2)  def add(a, b):
#         print(a + b)
#     x = add(2, 3)
#     print(x)
#     My prediction: 5, then None
def add(a, b):
    print(a + b)
x = add(2, 3)
print(x)

# 3)  def min_max(nums):
#         return min(nums), max(nums)
#     print(min_max([4, 9, 1]))
#     My prediction: (1, 9)
def min_max(nums):
    return min(nums), max(nums)
print(min_max([4, 9, 1]))

# 4)  print(divmod(17, 5))
#     My prediction: (3, 2)
print(divmod(17, 5))

# 5)  print(sorted(["kiwi", "fig", "mango"], key=len))
#     My prediction: ['fig', 'kiwi', 'mango']
print(sorted(["kiwi", "fig", "mango"], key=len))

# 6)  from math import ceil
#     print(ceil(4.1))
#     My prediction: 5  (ceil always rounds up)
from math import ceil
print(ceil(4.1))

# All my predictions matched the output, so no corrections needed.

print("-" * 30)


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
def get_total(nums):
    total = 0
    for n in nums:
        total += n
    return total                  # Bug 1: return was not indented, so it sat outside the function

result = get_total([10, 20, 30])
print(result)                     # Bug 2: total only exists inside the function, print result instead

with open("total.txt", "w") as f:   # Bug 3: "r" is read mode, we need "w" to write
    f.write(str(result))            # Bug 4: write() only takes strings, so convert with str()

print("-" * 30)


# ------------------------------------------------------------
# Task 4: Grade report from a CSV file
# ------------------------------------------------------------
def get_grade(marks):
    """Return a letter grade for the given marks."""
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


lines = []
total_marks = 0
count = 0

with open("marks.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        name = row["name"]
        marks = int(row["marks"])      # marks come in as strings
        lines.append(f"{name}: {marks} - {get_grade(marks)}")
        total_marks += marks
        count += 1

for line in lines:
    print(line)

with open("report.txt", "w") as out:
    for line in lines:
        out.write(line + "\n")

print(f"Class average: {total_marks / count}")

# Bonus: check the average with pandas
import pandas as pd
df = pd.read_csv("marks.csv")
print("pandas average:", df["marks"].mean())

print("-" * 30)


# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Option A: GC content
# GC content is the percentage of bases in a DNA sequence that are G or C.

def gc_content(seq):
    """Return the percentage of G and C bases in a DNA sequence."""
    seq = seq.upper()
    gc = seq.count("G") + seq.count("C")
    return round(gc / len(seq) * 100, 2)


print(gc_content("ATGCGC"))     # 66.67
print(gc_content("AATT"))       # 0.0
print(gc_content("GGCC"))       # 100.0

