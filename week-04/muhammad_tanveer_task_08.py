
# ============================================================
#  BioSkillz CodeStart - Python Foundations | Batch 01
#  TASK 08: Git & GitHub (Session 08)
# ============================================================
#
#  Name            : Muhammad Tanveer
#  GitHub username : libra-mtanveer316
#  Date            : 11 December 2026
#
#  File name       : muhammad_tanveer_task_08.py
#
#  GitHub Repo:
#  https://github.com/libra-mtanveer316/bioskillz-codestart-python-foundations
# ============================================================

# ############################################################
#  PART A: SESSION EXERCISES
# ############################################################

# ------------------------------------------------------------
# Exercise 1: Put the commands in order, then predict
# ------------------------------------------------------------

ex1_order = "C, B, D, A"

# 1. After git init in a folder with 2 files, git status says:
ex1_answer_1 = (
    "It says 'No commits yet' and lists both files under "
    "'Untracked files', because Git sees them but is not tracking "
    "them yet."
)

# 2. A commit only saves the change on your own computer.
ex1_answer_2 = (
    "No. A commit is saved only on my computer. "
    "The change reaches GitHub only after git push."
)

# 3. The dot means the current folder.
ex1_answer_3 = (
    "The dot means the current folder, so git add . stages "
    "all new and changed files in this folder and its subfolders."
)


# ------------------------------------------------------------
# Exercise 2: What went wrong?
# ------------------------------------------------------------

ex2_error_1 = (
    "Why: Git does not know who I am, so it cannot put an author "
    "on the commit. "
    'Fix: git config --global user.name "Muhammad Tanveer" and '
    'git config --global user.email "your-email@example.com"'
)

ex2_error_2 = (
    "Why: There is no branch called main with a commit on it yet "
    "(nothing was committed, or my branch is still called master). "
    'Fix: git add . then git commit -m "Add files" then '
    "git branch -M main then git push -u origin main"
)

ex2_error_3 = (
    "Why: I am in a folder that is not a Git repository "
    "(I never ran git init, or I am in the wrong folder). "
    "Fix: cd into my project folder, or run git init here."
)

ex2_error_4 = (
    "Why: GitHub already has commits that I do not have on my "
    "computer (for example a README created on the website), "
    "so my push was rejected. "
    "Fix: git pull origin main --allow-unrelated-histories "
    "(resolve conflicts if any), then git push."
)


# ------------------------------------------------------------
# Exercise 3: Build your repo
# ------------------------------------------------------------

repo_link = (
    "https://github.com/libra-mtanveer316/"
    "bioskillz-codestart-python-foundations"
)


# ############################################################
# PART B: TASKS
# ############################################################

# ------------------------------------------------------------
# Task 1: Push everything
# ------------------------------------------------------------

# Add filenames after checking your actual GitHub repository.
t1_files_in_repo = [
    # Add your verified Task 01 to Task 08 filenames here.
]


# ------------------------------------------------------------
# Task 2: README.md
# ------------------------------------------------------------

t2_readme_title = "# BioSkillz CodeStart: Python Foundations"

t2_readme = """
# BioSkillz CodeStart: Python Foundations

I am Muhammad Tanveer, a student in the BioSkillz CodeStart
Python Foundations Bootcamp (Batch 01).

## My Tasks

- Task 01: Python Basics
- Task 02: Python Fundamentals
- Task 03: Conditional Statements
- Task 04: Loops
- Task 05: Python Practice
- Task 06: Functions
- Task 07: NumPy and pandas
- Task 08: Git and GitHub

## Connect with Me

LinkedIn:
https://www.linkedin.com/in/muhammad-tanveer16039/

GitHub:
https://github.com/libra-mtanveer316
"""


# ------------------------------------------------------------
# Task 3: Your history
# ------------------------------------------------------------

# Run git log --oneline in your terminal and paste
# your actual output below.

t3_git_log = """

"""


# ------------------------------------------------------------
# Task 4: .gitignore
# ------------------------------------------------------------

t4_gitignore = """
__pycache__/
.venv/
*.pyc
.DS_Store
"""


# ------------------------------------------------------------
# Task 5: Clone test
# ------------------------------------------------------------

t5_commands = """
git clone https://github.com/libra-mtanveer316/bioskillz-codestart-python-foundations.git
cd bioskillz-codestart-python-foundations
echo "Cloned and edited from a second folder." >> README.md
git add README.md
git commit -m "Update README from cloned copy"
git push
"""


# ------------------------------------------------------------
# Summary: Check your answers
# ------------------------------------------------------------

answers = {
    "Exercise 1 order": ex1_order,
    "Repo link": repo_link,
    "README title": t2_readme_title,
    "Git log": t3_git_log.strip(),
    ".gitignore": t4_gitignore.strip(),
    "Clone commands": t5_commands.strip(),
}

for label, value in answers.items():
    status = "done" if value else "MISSING"
    print(f"{label:<18} {status}")

print("Task files listed:", len(t1_files_in_repo), "of 8")
