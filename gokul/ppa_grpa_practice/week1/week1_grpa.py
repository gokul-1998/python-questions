"""
WEEK 1 - GRADED PROGRAMMING ASSIGNMENT (GrPA)
Topics: print(), input(), strings, string concatenation, len(), slicing, arithmetic operators (**, //, %)

Each function = one question. The docstring is the question, the body is the
reference solution (the same code you would submit on the portal, wrapped in a
function). Run this file to self-check every solution against all test cases.
Practice notebook: week1_practice.ipynb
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
# QUESTION 1: Pattern of 1s
# =========================================================================
def grpa_q1():
    """
    Q1. Print the following pattern.

    ```text
    1
    11
    111
    1111
    11111
    ```
    """
    print('1')
    print('11')
    print('111')
    print('1111')
    print('11111')


# =========================================================================
# QUESTION 2: Pascal's triangle
# =========================================================================
def grpa_q2():
    """
    Q2. The following pattern is called the Pascal's triangle. Print it!

    ```text
       1
      1 1
     1 2 1
    1 3 3 1
    ```

    Note:
    1. There is a single space between any two consecutive numbers in every row.
    2. The number of spaces before the first number in each row keeps decreasing by exactly one unit from the first row to the last row.
    3. There are no spaces before the first number in the last row.
    4. There are no spaces after the last number in each row.
    """
    print('   1')
    print('  1 1')
    print(' 1 2 1')
    print('1 3 3 1')


# =========================================================================
# QUESTION 3: Append the length
# =========================================================================
def grpa_q3():
    """
    Q3. Accept a string as input and create a copy of this string. Now, insert the length of the original
    string at the end of this copy and print the final string to the console.

    Example 1
    Input:
        good
    Output:
        good4

    Example 2
    Input:
        abcdefg
    Output:
        abcdefg7
    """
    string = input()
    string_len = str(len(string))
    new_string = string + string_len
    print(new_string)


# =========================================================================
# QUESTION 4: Remainder of 2^100
# =========================================================================
def grpa_q4():
    """
    Q4. Accept an integer `x` as input. Find the remainder when $2^{100}$ is divided by `x` and print the output.

    Example 1
    Input:
        5
    Output:
        1

    Example 2
    Input:
        2
    Output:
        0
    """
    x = int(input())
    print(2 ** 100 % x)


# =========================================================================
# QUESTION 5: Vehicle state code
# =========================================================================
def grpa_q5():
    """
    Q5. You are given the registration number of a vehicle as input. Print the two letter state-code where
    the vehicle is registered. You can assume that there will be no change in the format of the
    registration number. But the state code may change.

    Example 1
    Input:
        TN 09 AV 1998
    Output:
        TN

    Example 2
    Input:
        AP 02 BK 1084
    Output:
        AP
    """
    regno = input()
    print(regno[0:2])


# =========================================================================
# SELF CHECK
# =========================================================================

if __name__ == "__main__":
    check('GRPA Question 1', grpa_q1, [
        ('', """1
11
111
1111
11111"""),
    ])
    check('GRPA Question 2', grpa_q2, [
        ('', """   1
  1 1
 1 2 1
1 3 3 1"""),
    ])
    check('GRPA Question 3', grpa_q3, [
        ('good', 'good4'),
        ('abcdefg', 'abcdefg7'),
        ('123456789', '1234567899'),
        ('aaa', 'aaa3'),
    ])
    check('GRPA Question 4', grpa_q4, [
        ('5', '1'),
        ('2', '0'),
        ('10', '6'),
        ('100', '76'),
    ])
    check('GRPA Question 5', grpa_q5, [
        ('TN 09 AV 1998', 'TN'),
        ('AP 02 BK 1084', 'AP'),
        ('KL 02 BK 4910', 'KL'),
        ('MH 13 GR 2491', 'MH'),
        ('PB 00 AW 1948', 'PB'),
    ])
    print("All Week 1 GRPA checks passed!")
