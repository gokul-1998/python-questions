# PPA & GrPA Practice (Weeks 1-8)

The programming assignment questions from `../solutions for pa,ga,ppa,grpa/Python.pdf`, one folder per week.

- **PPA** - Practice Programming Assignment
- **GrPA** - Graded Programming Assignment

## What is in each week folder

| File | What it is |
|---|---|
| `weekN_practice.ipynb` | The questions only, with an empty answer cell and a check cell under each question. Practise here. |
| `weekN_ppa.py` | PPA reference solutions. Each function's docstring is the question and its body is the solution. |
| `weekN_grpa.py` | GrPA reference solutions, in the same layout. |

Run a `.py` file (`python week3_ppa.py`) to check every solution in it against all test cases.

## How to practise in the notebook

1. Run the **Setup** cell.
2. Write your answer in the cell under the question.
   - **Program questions:** write your program inside the given function. Use `input()` and `print()` as you would on the portal.
   - **Function questions:** complete the function body. The check cell shows the portal's hidden driver code that reads the input and calls your function.
3. Run your answer cell, then the **Check** cell. It prints `✅ passed` if your answer is correct for every public and private test case. If not, it shows the input, the expected output and your output.

## Questions per week

| Week | PPA | GrPA | Topics |
|---|---|---|---|
| 1 | 5 | 5 | print, input, strings, slicing, arithmetic operators |
| 2 | 5 | 6 | if / elif / else, booleans, string comparison |
| 3 | 6 | 5 | loops, nested loops, primes, patterns |
| 4 | 6 | 4 | lists, split, matrices, while loops with sentinel input |
| 5 | 4 | 5 | functions, nested lists, tuples |
| 6 | 5 | 3 | dictionaries, sets, nested data (Scores dataset) |
| 7 | - | 5 | dictionaries, enumerate, matrices, recursion |
| 8 | 5 | - | string methods, nested lists, recursion |

The PDF has no PPA for week 7 and no GrPA for week 8.

## Corrections to the PDF

Each correction is also noted under its question.

- **Week 1 PPA Q3:** for input `123567` the PDF expects `!1234567!`. This is a typo; the correct output is `!123567!`.
- **Week 2 PPA Q1:** the PDF shows `16462.89` for input `128.3`. Python actually prints `16462.890000000003`.
- **Week 2 PPA Q2:** the PDF gives `X-axis` for the point (-3.2, -3). That point is in quadrant `III`.
- **Week 2 PPA Q4:** the PDF shows `pe` for `Atoms make up everythings.`. The real output is `p e`.
- **Week 6 GrPA Q2:** the PDF's answer has a variable-name typo and always returns `[]`. The solution here is corrected.
- **Week 6 GrPA Q1:** the expected output uses Python's `sorted()` order (`o'` comes before `only`).
- **Week 8 PPA Q4:** two test inputs in the PDF are not valid Python (`[*]` and a double comma). They are fixed here.
