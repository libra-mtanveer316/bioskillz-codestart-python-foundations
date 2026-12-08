
# ============================================================
#  BioSkillz CodeStart — Python Foundations | Batch 01
#  TASK 05: Dictionaries & Sets (Session 05)
# ============================================================
#
#  Name            : Muhammad Tanveer
#  GitHub username : https://github.com/libra-mtanveer316
#  Date            : 8 December 2026
#
# ============================================================


# ############################################################
#  PART A: SESSION EXERCISES (from the slides)
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Predict the output
# ------------------------------------------------------------

# 1)  d = {"a": 1, "b": 2}
#     print(d["b"])
#     My prediction: 2
d = {"a": 1, "b": 2}
print(d["b"])

# 2)  d = {"a": 1}
#     print(d.get("z", 0))
#     My prediction: 0  (z is not a key, so get() gives the default)
d = {"a": 1}
print(d.get("z", 0))

# 3)  d = {"x": 5}
#     d["x"] = 9
#     print(d)
#     My prediction: {'x': 9}
d = {"x": 5}
d["x"] = 9
print(d)

# 4)  print(len({"a": 1, "a": 2}))
#     My prediction: 1  (same key twice, so the second value replaces the first)
print(len({"a": 1, "a": 2}))

# 5)  print(len({1, 2, 2, 3}))
#     My prediction: 3  (the duplicate 2 disappears)
print(len({1, 2, 2, 3}))

# 6)  print(sorted({1, 2} | {2, 3}))
#     My prediction: [1, 2, 3]
print(sorted({1, 2} | {2, 3}))

print("-" * 30)


# ------------------------------------------------------------
# Exercise 2: Find and fix 4 bugs
# ------------------------------------------------------------
marks = {"Ali": 72, "Sara": 95}
print(marks["Ali"])           # Bug 1: keys are case-sensitive, "ali" should be "Ali"
marks["Omar"] = 64            # Bug 2: dictionaries don't have append(), assign with a key instead

for name, m in marks.items():  # Bug 3: looping over a dict only gives keys, need .items() for pairs
    print(name, m)

seen = set()                  # Bug 4: {} makes an empty dictionary, set() makes an empty set
seen.add(5)
print(seen)

print("-" * 30)


# ------------------------------------------------------------
# Exercise 3: Word frequency counter
# ------------------------------------------------------------
sentence = input("Sentence: ")
words = sentence.lower().split()

counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

for word, n in counts.items():
    print(f"{word}: {n}")

unique_words = set(words)
print("Unique words:", len(unique_words))

# Bonus: most common word
if counts:
    most_common = max(counts, key=counts.get)
    print(f"Most common word: {most_common} ({counts[most_common]})")

print("-" * 30)


# ############################################################
#  PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Student dictionary
# ------------------------------------------------------------
students = {
    "Ali": 72,
    "Sara": 95,
    "Omar": 64,
    "Hina": 88,
    "Zain": 80,
}

students["Ayesha"] = 91      # add a 6th student
students["Omar"] = 70        # update Omar's marks
del students["Zain"]         # delete one student

for name, m in students.items():
    print(f"{name}: {m}")

topper = max(students, key=students.get)
average = sum(students.values()) / len(students)

print(f"Topper: {topper} ({students[topper]})")
print(f"Average: {average}")

print("-" * 30)


# ------------------------------------------------------------
# Task 2: Predict the output
# ------------------------------------------------------------

# 1)  d = {"a": 1, "b": 2}
#     print(list(d.keys()))
#     My prediction: ['a', 'b']
d = {"a": 1, "b": 2}
print(list(d.keys()))

# 2)  d = {"a": 1}
#     d["b"] = d.get("b", 0) + 1
#     print(d)
#     My prediction: {'a': 1, 'b': 1}
d = {"a": 1}
d["b"] = d.get("b", 0) + 1
print(d)

# 3)  print("a" in {"a": 1, "b": 2}, 1 in {"a": 1, "b": 2})
#     My prediction: True False  (in only checks keys, and 1 is a value not a key)
print("a" in {"a": 1, "b": 2}, 1 in {"a": 1, "b": 2})

# 4)  s = {3, 1, 3, 2}
#     s.add(1)
#     print(len(s))
#     My prediction: 3  (the set is {1, 2, 3} and adding 1 again does nothing)
s = {3, 1, 3, 2}
s.add(1)
print(len(s))

# 5)  print(sorted({1, 2, 3} & {2, 3, 4}))
#     My prediction: [2, 3]
print(sorted({1, 2, 3} & {2, 3, 4}))

# 6)  student = {"name": "Ali", "marks": [72, 80]}
#     print(student["marks"][1])
#     My prediction: 80
student = {"name": "Ali", "marks": [72, 80]}
print(student["marks"][1])

# All my predictions matched the output, so no corrections needed.

print("-" * 30)


# ------------------------------------------------------------
# Task 3: Find and fix the bugs
# ------------------------------------------------------------
fruits = ["apple", "mango", "apple", "kiwi"]
count = {}
for f in fruits:
    count[f] = count.get(f, 0) + 1   # Bug 1: count[f] crashes with KeyError the first time, use .get(f, 0)

for fruit, n in count.items():       # Bug 2: the method is .items(), not .item()
    print(fruit, n)

unique = set(fruits)
print(sorted(unique)[0])             # Bug 3: sets have no positions, so unique[0] gives TypeError. Sort it first
print(sorted(unique))                # Bug 4: the bracket was not closed

print("-" * 30)


# ------------------------------------------------------------
# Task 4: Phone book
# ------------------------------------------------------------
contacts = {}

while True:
    print("\n1) Add  2) Search  3) Delete  4) Show  5) Quit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        number = input("Number: ")
        contacts[name] = number
        print("Contact saved.")

    elif choice == "2":
        name = input("Name: ")
        print(contacts.get(name, "Not found"))

    elif choice == "3":
        name = input("Name: ")
        if name in contacts:
            del contacts[name]
            print("Contact deleted.")
        else:
            print("That contact isn't in the phone book.")

    elif choice == "4":
        if len(contacts) == 0:
            print("Phone book is empty.")
        else:
            for name, number in contacts.items():
                print(f"{name}: {number}")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Please choose a number from 1 to 5.")

print("-" * 30)


# ------------------------------------------------------------
# Task 5: Your field
# ------------------------------------------------------------
# Option A: Base counter
# I ask for a DNA sequence and count A, T, G and C using a dictionary.

dna = input("Enter a DNA sequence: ").upper().strip()

base_counts = {"A": 0, "T": 0, "G": 0, "C": 0}
invalid = 0

for base in dna:
    if base in base_counts:
        base_counts[base] += 1
    else:
        invalid += 1

print(base_counts)
for base, n in base_counts.items():
    print(f"{base}: {n}")

if invalid > 0:
    print(f"Note: {invalid} character(s) were not A, T, G or C and were ignored.")
    