"""
WEEK 4 - GRADED PROGRAMMING ASSIGNMENT (GrPA)
Topics: lists, list methods (append, sort, index), split(), string methods, nested lists (matrices), while loops with sentinel input

Each function = one question. The docstring is the question, the body is the
reference solution (the same code you would submit on the portal, wrapped in a
function). Run this file to self-check every solution against all test cases.
Practice notebook: week4_practice.ipynb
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
# QUESTION 1: Standard deviation
# =========================================================================
def grpa_q1():
    """
    Q1. Calculate the standard deviation, rounded to two decimals, of the numbers entered by the user on
    multiple lines. If the user gives the value `END` then that is the end of the data points.
    $X_i$ are the data points and $\\bar{X}$ is the average of the data points.

    $$\\sigma = \\sqrt{\\frac{\\sum_{i}^{n}(X_i - \\bar{X})^2}{n - 1}}$$

    Print the answer with exactly two decimal places (e.g. `f'{sd:.2f}'`).

    Example 1
    Input:
        1
        2
        3
        4
        5
        6
        7
        8
        9
        END
    Output:
        2.74

    Example 2
    Input:
        124
        1124
        -1342
        -214
        -153
        -215
        -15
        END
    Output:
        721.94
    """
    S, l = 0, []
    x = input()
    while x != 'END':
        l.append(float(x))
        x = input()

    if len(l) > 1:       # only one value would lead to a division by zero
        avg = sum(l) / len(l)
        for i in l:
            S += (i - avg) ** 2
        SD = (S / (len(l) - 1)) ** 0.5
        print(f'{SD:.2f}')


# =========================================================================
# QUESTION 2: Maximum nesting depth
# =========================================================================
def grpa_q2():
    """
    Q2. Write a program to accept a string from the user that contains `(` and `)` brackets. If the string
    has properly matched parentheses, then print the maximum nesting depth. If the brackets are
    not properly matched, print `Not matched`.

    Note:
    - Parentheses `(` and `)` are matched if every `(` has a matching `)` after it.
    - `!(a)b` has a nesting depth of 1. `a1(ad(d4)2)a4` has a depth of 2 and so on.

    Example 1
    Input:
        (7)(a
    Output:
        Not matched

    Example 2
    Input:
        a)*(?
    Output:
        Not matched

    Example 3
    Input:
        ((jkl)78(A)&l(8(dd(FJI:),):)?)
    Output:
        4
    """
    s = input()
    max_depth = 0
    match = True
    if s.count("(") == s.count(")"):
        depth = 0
        for i in s:
            if i == "(":
                depth = depth + 1
                if depth > max_depth:
                    max_depth = depth
            elif i == ")":
                depth = depth - 1
                if depth == -1:        # a ')' came before its '('
                    match = False
                    break
    else:
        match = False
    if match == True:
        print(max_depth)
    else:
        print("Not matched")


# =========================================================================
# QUESTION 3: Pairs whose sum is present
# =========================================================================
def grpa_q3():
    """
    Q3. Write a program to obtain integers on multiple lines and print all pairs where the sum of the two
    integers is present in the obtained input. Print each pair as `a b` on its own line.

    Note:
    - The output should be in non-descending order with respect to the first printed number in the line.
    - The final line of input will be an empty line.

    Example 1
    Input:
        1
        6
        8
        9

    Output:
        1 8
        8 1

    Example 2
    Input:
        6
        2
        9
        4
        8
        4
        6
        3
        7
        2

    Output:
        2 2
        2 4
        2 4
        2 6
        2 6
        2 7
        2 2
        2 4
        2 4
        2 6
        2 6
        2 7
        3 4
        3 4
        3 6
        3 6
        4 2
        4 2
        4 3
        4 4
        4 2
        4 2
        4 3
        4 4
        6 2
        6 2
        6 3
        6 2
        6 2
        6 3
        7 2
        7 2
    """
    l = []
    n = input()
    while n:
        l.append(int(n))
        n = input()
    l.sort()     # sorting keeps the output in non-descending order

    for i in range(len(l)):
        for j in range(len(l)):
            if l[i] + l[j] in l and i != j:   # i != j: do not pair an element with itself
                print(l[i], l[j])


# =========================================================================
# QUESTION 4: Rotate matrix anti-clockwise
# =========================================================================
def grpa_q4():
    """
    Q4. Write a program to obtain a matrix from the user and rotate it in the anti-clockwise direction by 90 degrees.

    Note:
    - The user input will be on multiple lines.
    - Each line represents the elements of a row, separated by spaces (elements may be any text, not only numbers).
    - The final line of input will be an empty line.
    - No space at the end of a line (also in your output).

    Example 1
    Input:
        1 2 3
        4 5 6

    Output:
        3 6
        2 5
        1 4

    Example 2
    Input:
        a b
        c d

    Output:
        b d
        a c
    """
    # create a nested list from the input
    M = []
    row = input()
    while row:
        t = []
        for i in row.strip().split(' '):
            t.append(i)
        M.append(t)
        row = input()

    # new nested list for the rotated matrix
    M_ = []
    for i in range(len(M[0])):
        M_.append([])
        for j in range(len(M)):
            M_[i].append(0)

    # transpose
    for i in range(len(M)):
        for j in range(len(M[0])):
            M_[j][i] = M[i][j]

    # flip the rows of the transposed matrix
    M_ = M_[::-1]

    for i in range(len(M_)):
        for j in range(len(M_[0])):
            if j != len(M_[0]) - 1:
                print(M_[i][j], end=' ')
            else:
                print(M_[i][j], end='')
        print()


# =========================================================================
# SELF CHECK
# =========================================================================

if __name__ == "__main__":
    check('GRPA Question 1', grpa_q1, [
        ("""1
2
3
4
5
6
7
8
9
END""", '2.74'),
        ("""124
1124
-1342
-214
-153
-215
-15
END""", '721.94'),
        ("""1
1
1
1
1
1
1
END""", '0.00'),
        ("""10
-5
2
-1
0
0
0
0
0
7
END""", '4.24'),
        ("""1.531
1.32523
4.32143
9.524
8.2452
END""", '3.77'),
        ("""1.234e5
-9.234e4
-73e3
-43332
98245
4e3
END""", '90089.92'),
    ])
    check('GRPA Question 2', grpa_q2, [
        ('(7)(a', 'Not matched'),
        ('a)*(?', 'Not matched'),
        ('((jkl)78(A)&l(8(dd(FJI:),):)?)', '4'),
        ('(hhfgfhh(ffff))9())', 'Not matched'),
        ('a)(*)(?', 'Not matched'),
        ('((((aaaaa)AA)AA)A)SS(S(S(S(D(D(D(D)))))))', '7'),
    ])
    check('GRPA Question 3', grpa_q3, [
        ("""1
6
8
9
""", """1 8
8 1"""),
        ("""6
2
9
4
8
4
6
3
7
2
""", """2 2
2 4
2 4
2 6
2 6
2 7
2 2
2 4
2 4
2 6
2 6
2 7
3 4
3 4
3 6
3 6
4 2
4 2
4 3
4 4
4 2
4 2
4 3
4 4
6 2
6 2
6 3
6 2
6 2
6 3
7 2
7 2"""),
        ("""2
-10
9
-10
6
-5
6
-8
-3
8
""", """-10 2
-10 2
-5 -3
-5 2
-3 -5
-3 9
2 -10
2 -10
2 -5
2 6
2 6
6 2
6 2
9 -3"""),
        ("""2
4
7
6
4
""", """2 4
2 4
4 2
4 2"""),
        ("""624
620
566
623
340
693
333
446
827
728
""", ''),
    ])
    check('GRPA Question 4', grpa_q4, [
        ("""1 2 3
4 5 6
""", """3 6
2 5
1 4"""),
        ("""a b
c d
""", """b d
a c"""),
        ("""1 2 0 0 0
9 8 7 6 1
""", """0 1
0 6
0 7
2 8
1 9"""),
        ("""0.987 0.1 0.0
0.0 0.0 0.0
1.1 567 43
0 9.8 -7.3
""", """0.0 0.0 43 -7.3
0.1 0.0 567 9.8
0.987 0.0 1.1 0"""),
        ("""ab bc ce ef
gh hi ij jk
lm mn no pq
""", """ef jk pq
ce ij no
bc hi mn
ab gh lm"""),
        ("""* * * *
* * . .
""", """* .
* .
* *
* *"""),
    ])
    print("All Week 4 GRPA checks passed!")
