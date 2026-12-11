"""
WEEK 2 - PRACTICE PROGRAMMING ASSIGNMENT (PPA)
Topics: if / elif / else, nested conditions, comparison and logical operators, booleans, string slicing and comparison

Each function = one question. The docstring is the question, the body is the
reference solution (the same code you would submit on the portal, wrapped in a
function). Run this file to self-check every solution against all test cases.
Practice notebook: week2_practice.ipynb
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
# QUESTION 1: Piecewise function
# =========================================================================
def ppa_q1():
    """
    Q1. Evaluate the below piecewise function using Python.

    $$
    y = \\begin{cases} x + 2 & 0 < x < 10 \\\\ x^2 + 2 & 10 \\le x \\\\ 0 & \\text{otherwise} \\end{cases}
    $$

    The value of the variable `x` should be a numerical input from the user (it can be a decimal number).
    Print `y`.

    Note: For input 128.3 the PDF shows 16462.89 (rounded for display); Python actually prints 16462.890000000003.

    Example 1
    Input:
        5
    Output:
        7.0

    Example 2
    Input:
        15
    Output:
        227.0
    """
    x = float(input())
    if 0 < x < 10:
        y = x + 2
    elif 10 <= x:
        y = x ** 2 + 2
    else:
        y = 0
    print(y)


# =========================================================================
# QUESTION 2: Quadrant of a point
# =========================================================================
def ppa_q2():
    """
    Q2. Write a Python code to find the quadrant of a point taken as input from the user. The input is
    given in 2 lines with the first and second lines representing the x coordinate and y coordinate of
    the point respectively. The possible outputs are `I`, `II`, `III`, `IV`, `X-axis`, `Y-axis`, and `Origin`.
    Any other output will not be accepted. Take care of the upper and lower cases while printing the output.

    Note: The PDF lists X-axis as the output for (-3.2, -3); that point is in quadrant III.

    Example 1
    Input:
        1
        2
    Output:
        I

    Example 2
    Input:
        1.8
        -1
    Output:
        IV
    """
    x = float(input())
    y = float(input())

    if x > 0:
        if y > 0:
            print('I')
        elif y < 0:
            print('IV')
        else:
            print('X-axis')
    elif x < 0:
        if y > 0:
            print('II')
        elif y < 0:
            print('III')
        else:
            print('X-axis')
    else:
        if y != 0:
            print('Y-axis')
        else:
            print('Origin')


# =========================================================================
# QUESTION 3: Equation of a line
# =========================================================================
def ppa_q3():
    """
    Q3. Write a Python code to realize the equation of a line given 2 points $(x_1, y_1)$ and $(x_2, y_2)$.
    The input is in 5 lines where the first, second, third and fourth lines represent $x_1$, $y_1$, $x_2$
    and $y_2$ respectively. The fifth line corresponds to $x_3$. Determine $y_3$ using the line equation given below.

    $$\\frac{x - x_1}{x_2 - x_1} = \\frac{y - y_1}{y_2 - y_1}$$

    The output should be `Vertical Line` if the line is vertical. In other cases, the output should be 2 lines,
    where the first line is the value of $y_3$ and the second line indicates whether the slope of the line is
    positive or negative. Print `Positive Slope` and `Negative Slope` accordingly
    (and `Horizontal Line` when the slope is 0).

    Example 1
    Input:
        1
        2
        1
        6
        5
    Output:
        Vertical Line

    Example 2
    Input:
        1
        4
        5
        6
        2
    Output:
        4.5
        Positive Slope
    """
    x1, y1 = float(input()), float(input())
    x2, y2 = float(input()), float(input())
    x3 = float(input())
    if x1 != x2:
        m = (y2 - y1) / (x2 - x1)
        y3 = y1 + m * (x3 - x1)
        print(y3)
        if m == 0:
            print('Horizontal Line')
        elif m > 0:
            print('Positive Slope')
        else:
            print('Negative Slope')
    else:
        print('Vertical Line')


# =========================================================================
# QUESTION 4: Middle three characters
# =========================================================================
def ppa_q4():
    """
    Q4. Accept a string and print a new string formed using the middle three characters. If the input
    string is of even length, make the string of odd length as below:
    - add a period `.` at the end if it is not there,
    - otherwise remove the period `.`

    Note: Trailing spaces are ignored when checking. For 'Atoms make up everythings.' the PDF shows 'pe' but the real output is 'p e'.

    Example 1
    Input:
        Peter Piper picked a peck of pickled peppers.
    Output:
        pec

    Example 2
    Input:
        floccinaucinihilipilification
    Output:
        hil
    """
    input_string = input()
    length = len(input_string)
    if length % 2 == 0:
        if input_string[length - 1] == '.':
            input_string = input_string[0 : length - 1]
        else:
            input_string = input_string + "."
    middle_position = length // 2
    output_string = input_string[middle_position - 1 : middle_position + 2]
    print(output_string)


# =========================================================================
# QUESTION 5: Boolean truth table
# =========================================================================
def ppa_q5():
    """
    Q5. Evaluate the output `d` based on three given Boolean inputs `a`, `b` and `c` (one per line, each `True` or `False`).

    | a | b | c | d |
    |---|---|---|---|
    | False | False | False | False |
    | False | False | True | True |
    | False | True | False | False |
    | False | True | True | True |
    | True | False | False | True |
    | True | False | True | True |
    | True | True | False | False |
    | True | True | True | True |

    Example 1
    Input:
        True
        False
        True
    Output:
        True

    Example 2
    Input:
        True
        True
        True
    Output:
        True

    Example 3
    Input:
        False
        False
        False
    Output:
        False
    """
    a = input() == 'True'
    b = input() == 'True'
    c = input() == 'True'
    d = a and not b or c
    print(d)


# =========================================================================
# SELF CHECK
# =========================================================================

if __name__ == "__main__":
    check('PPA Question 1', ppa_q1, [
        ('5', '7.0'),
        ('15', '227.0'),
        ('-100', '0'),
        ('0', '0'),
        ('7', '9.0'),
        ('10', '102.0'),
        ('128.3', '16462.890000000003'),
    ])
    check('PPA Question 2', ppa_q2, [
        ("""1
2""", 'I'),
        ("""1.8
-1""", 'IV'),
        ("""0.0
0""", 'Origin'),
        ("""7.0
0""", 'X-axis'),
        ("""0
-14.12""", 'Y-axis'),
        ("""-3.2
-3""", 'III'),
        ("""0.1
0.98""", 'I'),
        ("""1.2
-7.09""", 'IV'),
        ("""-7.09
1.2""", 'II'),
    ])
    check('PPA Question 3', ppa_q3, [
        ("""1
2
1
6
5""", 'Vertical Line'),
        ("""1
4
5
6
2""", """4.5
Positive Slope"""),
        ("""1
1
-1
5.3
0""", """3.15
Negative Slope"""),
        ("""1
1
1
5.3
0""", 'Vertical Line'),
        ("""5.3
1
1
1
0""", """1.0
Horizontal Line"""),
        ("""5.3
1
1
0.5
0""", """0.38372093023255816
Positive Slope"""),
    ])
    check('PPA Question 4', ppa_q4, [
        ('Peter Piper picked a peck of pickled peppers.', 'pec'),
        ('floccinaucinihilipilification', 'hil'),
        ('Look before you leap', 're'),
        ('Readability counts.', 'ity'),
        ('counting clocks', 'ng'),
        ('Atoms make up everythings.', 'p e'),
    ])
    check('PPA Question 5', ppa_q5, [
        ("""True
False
True""", 'True'),
        ("""True
True
True""", 'True'),
        ("""False
False
False""", 'False'),
        ("""False
False
True""", 'True'),
        ("""False
True
False""", 'False'),
        ("""False
True
True""", 'True'),
        ("""True
False
False""", 'True'),
        ("""True
True
False""", 'False'),
    ])
    print("All Week 2 PPA checks passed!")
