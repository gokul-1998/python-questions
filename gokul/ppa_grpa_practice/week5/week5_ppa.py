"""
WEEK 5 - PRACTICE PROGRAMMING ASSIGNMENT (PPA)
Topics: functions (def, parameters, return), nested lists / matrices, tuples and sequence unpacking, calling helper functions

Each function = one question. The docstring is the question, the body is the
reference solution (the same code you would submit on the portal, wrapped in a
function). Run this file to self-check every solution against all test cases.
Practice notebook: week5_practice.ipynb
"""

import builtins, contextlib, io


def run_program(program, input_text):
    """Run program() feeding input_text to input(); return what it printed."""
    lines = iter(input_text.split("\n")) if input_text else iter([])
    output = io.StringIO()
    real_input = builtins.input
    builtins.input = lambda prompt="": next(lines)
    try:
        with contextlib.redirect_stdout(output):
            program()
    finally:
        builtins.input = real_input
    return output.getvalue()


def _clean(text):
    rows = [row.rstrip() for row in text.split("\n")]
    while rows and rows[-1] == "":
        rows.pop()
    return "\n".join(rows)


def check(name, program, tests):
    """tests = [(input_text, expected_output), ...]"""
    for number, (given, expected) in enumerate(tests, 1):
        try:
            got = run_program(program, given)
        except StopIteration:
            raise AssertionError(f"{name} - test {number}: your code called input() more times than there are input lines\nInput:\n{given}") from None
        except Exception as error:
            raise AssertionError(f"{name} - test {number}: your code raised {type(error).__name__}: {error}\nInput:\n{given}") from None
        if _clean(got) != _clean(expected):
            raise AssertionError(
                f"{name} - test {number} failed\n"
                f"Input:\n{given}\n\nExpected output:\n{_clean(expected)}\n\nYour output:\n{_clean(got)}"
            )
    print(f"\u2705 {name} passed ({len(tests)} tests)")


# =========================================================================
# QUESTION 1: Solve two linear equations
# =========================================================================
def solve(eq1, eq2):
    '''Return solution (x, y) as output'''
    a1, b1, c1 = eq1          # sequence unpacking
    a2, b2, c2 = eq2
    # eliminate the variables x and y by substitution
    x = (b1 * c2 - b2 * c1) / (a1 * b2 - a2 * b1)
    y = (c1 * a2 - c2 * a1) / (a1 * b2 - a2 * b1)
    # the solution is always a pair of integers, so int() loses nothing
    return int(x), int(y)


# hidden driver code from the portal: reads input, calls the function, prints
PPA_Q1_DRIVER = '''
eq1 = [int(word) for word in input().split()]
eq2 = [int(word) for word in input().split()]
x, y = solve(eq1, eq2)
print(x, y)
'''


def ppa_q1():
    """
    Q1. Solve the following system of linear equations:

    $$a_1x + b_1y + c_1 = 0$$
    $$a_2x + b_2y + c_2 = 0$$

    **Assumptions**
    - All coefficients are non-zero integers.
    - The system has a unique solution.
    - The solution will always be a pair of integers.

    **Task**

    The coefficients will be given as lists of integers: `eq1 = [a1, b1, c1]` and `eq2 = [a2, b2, c2]`.
    Write a function named `solve` that accepts these two lists as input and returns the solution `(x, y)`
    as output. Do not modify the name of the function.

    Input format (read by the driver code): two lines, each with three space-separated coefficients.
    The driver prints `x y`.

    Note
    - You don't need to accept the input from the user or print the output to the console. This is done
      by the hidden driver code (shown in the notebook check cell).
    - You only need to fill in the body of the function.

    Example 1
    Input:
        1 -2 6
        3 5 -15
    Output:
        0 3

    Example 2
    Input:
        10 -4 -58
        6 4 10
    Output:
        3 -7
    """
    exec(PPA_Q1_DRIVER, globals())


# =========================================================================
# QUESTION 2: Transpose of a matrix
# =========================================================================
def transpose(mat):
    '''Returns transpose of mat'''
    trans = []
    m, n = len(mat), len(mat[0])     # mat is of dimensions m x n
    # go from top->bottom, then left->right (column-first)
    for j in range(n):
        trans.append([])
        for i in range(m):
            trans[j].append(mat[i][j])
    return trans


# hidden driver code from the portal: reads input, calls the function, prints
PPA_Q2_DRIVER = '''
dims = input().split()
m, n = int(dims[0]), int(dims[1])
mat = []
for i in range(m):
    mat.append([])
    for num in input().split():
        mat[i].append(int(num))

trans = transpose(mat)
for i in range(n):
    for j in range(m):
        if j != m - 1:
            print(trans[i][j], end=' ')
        else:
            print(trans[i][j])
'''


def ppa_q2():
    """
    Q2. Find the transpose of a given matrix:

    $$\\begin{bmatrix} a_1 & a_2 & a_3 \\\\ b_1 & b_2 & b_3 \\end{bmatrix} \\rightarrow
    \\begin{bmatrix} a_1 & b_1 \\\\ a_2 & b_2 \\\\ a_3 & b_3 \\end{bmatrix}$$

    **Assumptions**
    - All cells in the matrix are integers.
    - The dimension of the matrix is $m \\times n$, where $m, n \\ge 1$. The first line in the input will have the dimension as space-separated integers.
    - The next $m$ lines in the input will be a sequence of $n$ space-separated integers.
    - The output will be the transpose of this matrix. Each row of the matrix is printed as a sequence of space-separated integers.

    **Task**

    Write a function `transpose` that accepts a matrix (a nested list) as input and returns its transpose.

    Note
    - You don't need to accept the input from the user or print the output to the console. This is done
      by the hidden driver code (shown in the notebook check cell).
    - You only need to fill in the body of the function.

    Example 1
    Input:
        3 2
        1 2
        3 4
        5 6
    Output:
        1 3 5
        2 4 6

    Example 2
    Input:
        2 4
        1 2 3 4
        5 6 7 8
    Output:
        1 5
        2 6
        3 7
        4 8
    """
    exec(PPA_Q2_DRIVER, globals())


# =========================================================================
# QUESTION 3: Files and folders
# =========================================================================
# look for .py or .cpp extension
def is_code(path):
    if path[-3:] == '.py' or path[-4:] == '.cpp':
        return True
    return False


# look for .jpg or .png extension
def is_image(path):
    if path[-4:] == '.jpg' or path[-4:] == '.png':
        return True
    return False


# a file is either a code file or an image
def is_file(path):
    return is_code(path) or is_image(path)


# a folder is the negation of a file
def is_folder(path):
    return not is_file(path)


# split the string on / and count the parts
def level(path):
    return len(path.strip('/').split('/'))


# hidden driver code from the portal: reads input, calls the function, prints
PPA_Q3_DRIVER = '''
path = input()
print(is_folder(path))
print(is_file(path))
print(is_code(path))
print(is_image(path))
print(level(path))
'''


def ppa_q3():
    """
    Q3. In large-scale programming projects, organizing files and folders becomes crucial. Consider the
    following folder structure. The path to a file is expressed in the following manner:

    ```text
    /home
    /home/mark
    /home/mark/facebook
    /home/mark/facebook/src
    /home/mark/facebook/src/newsfeed.py
    ```

    - Line-1: The `/home` folder is like a huge palace. Users have their own rooms in it. This folder is at level-1.
    - Line-2: In the home folder, we have a user named `mark`. `/home/mark` is his room. This folder is at level-2.
    - Line-3: Mark is working on a project called `facebook`, naturally within his room. This folder is at level-3.
    - Line-4: Within this project, he maintains a folder named `src` to store all his Python files. This folder is at level-4.
    - Line-5: The path points to `newsfeed.py`, one of the files in the folder. This file is at level-5.

    The level of a file or folder quantifies its depth within the folder structure.

    **Assumptions**
    - There are only two types of entities: files and folders.
    - Files could end with one of the following extensions: `.py` (code), `.cpp` (code), `.jpg` (image), `.png` (image).
    - Only files can reside in folders. Folders cannot be present in files.
    - Folder names will always be alphanumeric characters.

    **Task** - given a path, write the following five functions:
    - `is_folder(path)`: returns `True` if the path points to a folder, `False` otherwise
    - `is_file(path)`: returns `True` if the path points to a file, `False` otherwise
    - `is_code(path)`: returns `True` if the path points to a code file, `False` otherwise
    - `is_image(path)`: returns `True` if the path points to an image file, `False` otherwise
    - `level(path)`: returns the level at which it is found

    Do not print anything. The driver prints the results of `is_folder`, `is_file`, `is_code`, `is_image`
    and `level` (in this order), one per line.

    Example 1
    Input:
        /home/mark/facebook/src/newsfeed.py
    Output:
        False
        True
        True
        False
        5

    Example 2
    Input:
        /home/guido/microsoft/secret/mystery/src
    Output:
        True
        False
        False
        False
        6

    Example 3
    Input:
        /home/einstein/relativity.jpg
    Output:
        False
        True
        False
        True
        3
    """
    exec(PPA_Q3_DRIVER, globals())


# =========================================================================
# QUESTION 4: Pearson correlation
# =========================================================================
def pearson_correlation(x, y):
    if len(x) != len(y):
        return 0.0
    n = len(x)
    sum_x, sum_y = 0.0, 0.0
    for i in range(n):
        sum_x, sum_y = sum_x + x[i], sum_y + y[i]
    mean_x, mean_y = sum_x / n, sum_y / n
    numerator, denominator_x, denominator_y = 0.0, 0.0, 0.0
    for i in range(n):
        numerator += (x[i] - mean_x) * (y[i] - mean_y)
        denominator_x += (x[i] - mean_x) ** 2
        denominator_y += (y[i] - mean_y) ** 2
    denominator = (denominator_x ** 0.5) * (denominator_y ** 0.5)
    pearson_corr = numerator / denominator
    return round(pearson_corr, 1)


# hidden driver code from the portal: reads input, calls the function, prints
PPA_Q4_DRIVER = '''
x, y = input().split(), input().split()
for i in range(len(x)):
    x[i], y[i] = float(x[i]), float(y[i])
print(pearson_correlation(x, y))
'''


def ppa_q4():
    """
    Q4. The Pearson correlation coefficient, `r(x, y)`, is a measure of association between two continuous
    variables `x` and `y`. It is defined as:

    $$r(x,y) = \\frac{\\sum_{i=1}^{n}(x_i-\\bar{x})(y_i-\\bar{y})}{\\sqrt{\\sum_{i=1}^{n}(x_i-\\bar{x})^2}\\cdot\\sqrt{\\sum_{i=1}^{n}(y_i-\\bar{y})^2}}$$

    | Symbol | Meaning |
    |---|---|
    | $n$ | number of data points (count of numbers) |
    | $x_i$ | i-th value of the variable $x$ |
    | $y_i$ | i-th value of the variable $y$ |
    | $\\bar{x}$ | mean (average) value of $x$ |
    | $\\bar{y}$ | mean (average) value of $y$ |

    Implement the body of the function `pearson_correlation`. The input is two lists of `float` values:
    `x` and `y`. Each floating point number is limited to 2 places after the decimal.
    - The function should return the correlation coefficient as a `float` value rounded to 1 decimal place.
    - The function should return `0.0` when the lengths of the two input lists are unequal.

    Input format (read by the driver code): two lines of space-separated numbers (x values, then y values).

    Note
    - You don't need to accept the input from the user or print the output to the console. This is done
      by the hidden driver code (shown in the notebook check cell).
    - You only need to fill in the body of the function.

    Example 1
    Input:
        1 2 3 4 5 6 7 8 9
        1 2 3 2 3 4 3 4 5
    Output:
        0.9

    Example 2
    Input:
        1.0 2.0 3.0 4.0 5.0 6.0 7.0 8.0 9.0 10.0
        -1.0 -2.0 -3.0 -4.0 -5.0 -1.0 -2.0 -3.0 -4.0 -5.0
    Output:
        -0.5
    """
    exec(PPA_Q4_DRIVER, globals())


# =========================================================================
# SELF CHECK
# =========================================================================

if __name__ == "__main__":
    check('PPA Question 1', ppa_q1, [
        ("""1 -2 6
3 5 -15""", '0 3'),
        ("""10 -4 -58
6 4 10""", '3 -7'),
        ("""2 -1 -3
3 2 -1""", '1 -1'),
        ("""-3 2 34
5 -3 -56""", '10 -2'),
    ])
    check('PPA Question 2', ppa_q2, [
        ("""3 2
1 2
3 4
5 6""", """1 3 5
2 4 6"""),
        ("""2 4
1 2 3 4
5 6 7 8""", """1 5
2 6
3 7
4 8"""),
        ("""1 5
1 2 3 4 5""", """1
2
3
4
5"""),
        ("""3 3
1 2 3
4 5 6
7 8 9""", """1 4 7
2 5 8
3 6 9"""),
    ])
    check('PPA Question 3', ppa_q3, [
        ('/home/mark/facebook/src/newsfeed.py', """False
True
True
False
5"""),
        ('/home/guido/microsoft/secret/mystery/src', """True
False
False
False
6"""),
        ('/home/einstein/relativity.jpg', """False
True
False
True
3"""),
        ('/home', """True
False
False
False
1"""),
        ('/home/numpy', """True
False
False
False
2"""),
        ('/home/project/something/jpg', """True
False
False
False
4"""),
        ('/home/random/image.png', """False
True
False
True
3"""),
        ('/home/d1/d2/d3/d4/d5/file1.cpp', """False
True
True
False
7"""),
    ])
    check('PPA Question 4', ppa_q4, [
        ("""1 2 3 4 5 6 7 8 9
1 2 3 2 3 4 3 4 5""", '0.9'),
        ("""1.0 2.0 3.0 4.0 5.0 6.0 7.0 8.0 9.0 10.0
-1.0 -2.0 -3.0 -4.0 -5.0 -1.0 -2.0 -3.0 -4.0 -5.0""", '-0.5'),
        ("""10.0 8.0 13.0 9.0 11.0 14.0 6.0 4.0 12.0 7.0 5.0
8.04 6.95 7.58 8.81 8.33 9.96 7.24 4.26 10.84 4.82 5.68""", '0.8'),
        ("""10.0 8.0 13.0 9.0 11.0 14.0 6.0 4.0 12.0 7.0 5.0
9.14 8.14 8.74 8.77 9.26 8.10 6.13 3.10 9.13 7.26 4.74""", '0.8'),
        ("""10.0 8.0 13.0 9.0 11.0 14.0 6.0 4.0 12.0 7.0 5.0
7.46 6.77 12.74 7.11 7.81 8.84 6.08 5.39 8.15 6.42 5.73""", '0.8'),
        ("""8.0 8.0 8.0 8.0 8.0 8.0 8.0 19.0 8.0 8.0 8.0
6.58 5.76 7.71 8.84 8.47 7.04 5.25 12.50 5.56 7.91 6.89""", '0.8'),
        ("""1.0 2.0 3.0 4.0 5.0 6.0 7.0 8.0 9.0 10.0
10.0 9.0 8.0 7.0 6.0 5.0 4.0 3.0 2.0 1.0""", '-1.0'),
        ("""1.0 2.0 3.0 4.0 5.0 6.0 7.0 8.0 9.0 10.0
1.0 2.0 3.0 4.0 5.0 6.0 7.0 8.0 9.0 10.0""", '1.0'),
        ("""0 1 2 3 4 5 5 4 3 2 1 0
5 4 3 2 1 0 0 1 2 3 4 5""", '-1.0'),
        ("""1.1 2.2 3.3 4.4 5.5 6.6 -7.7 -8.8 -9.9
-1 -2 -3 -2 -3 -4 3 4 5""", '-1.0'),
        ("""1.1 2.2 3.3 4.4 5.5 6.6 7.7 8.8 9.9
-1.1 -2.2 -3.3 -4.4 -5.5 -6.6 -7.7 -8.8 -9.9""", '-1.0'),
    ])
    print("All Week 5 PPA checks passed!")
