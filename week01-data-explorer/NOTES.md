# Week 01 – Learning Notes

## Learning Resources

### 1. Git and GitHub for Beginners – freeCodeCamp
Status: Completed

https://www.youtube.com/watch?v=RGOj5yH7evk

I learned how Git tracks changes, how to create
branches, commit changes, and work with remote
repositories.

### 2. GitHub Skills – Introduction to GitHub
Status: Completed

https://github.com/skills/introduction-to-github

I practiced creating branches, making commits,
opening pull requests, and merging changes.

### 3. MIT Missing Semester
Status: Selected lectures studied and practiced

https://missing.csail.mit.edu/

I studied the shell, command-line environment,
and Git. I practiced terminal commands, pipes,
redirection, shell scripts, and version control.

### 4. Kaggle Python and Pandas
Status: In progress

https://www.kaggle.com/learn/python
https://www.kaggle.com/learn/pandas

I completed the introductory Python exercises
and applied Python and Pandas concepts while
building the Data Explorer project.

## Technical Skills Learned

- Managing Python environments and dependencies with uv.
- Reading and analyzing CSV files using Pandas.
- Identifying missing values and column data types.
- Calculating descriptive statistics.
- Creating charts using Matplotlib and Seaborn.
- Organizing Python code into reusable functions.
- Building a CLI using argparse.
- Configuring a CLI entry point in pyproject.toml.
- Writing automated tests using Pytest.
- Checking and fixing code quality issues using Ruff.

## Challenges and Solutions

### Incorrect working directory

Python could not locate explore.py because I was
running the command from the repository root.
I solved this by navigating to the project folder.

### Duplicate project configuration

Empty pyproject.toml and uv.lock files caused uv
to create a separate virtual environment.
I removed the duplicate files and used the shared
repository environment.

### Python indentation error

Pytest could not collect the tests because of
incorrect indentation. I corrected the function
indentation and successfully ran all five tests.

### Import formatting

Ruff detected an incorrectly formatted import block.
I fixed it using Ruff and reran the tests.

## Final Results

- Successfully implemented the required CLI command.
- Analyzed 1,000 student records.
- Generated three visualization charts.
- Passed all five automated tests locally.
- Passed all Ruff checks locally.

## What I Want to Improve

- Complete the remaining Kaggle exercises.
- Improve my Python programming independence.
- Handle invalid CSV files more effectively.
- Add customizable chart options.
- Improve my understanding of automated testing.
