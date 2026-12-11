"""
WEEK 1 - PRACTICE PROGRAMMING ASSIGNMENT (PPA)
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
# QUESTION 1: Print the given lines
# =========================================================================
def ppa_q1():
    """
    Q1. Print the following lines in Python (exactly as shown):

    ```text
    89074562
    Hii!!
    $$Howareyou??
    10*10 = 100
    (12 > 10) and True
    I am here to learn "python"
    ```
    """
    print('89074562')
    print('Hii!!')
    print('$$Howareyou??')
    print('10*10 = 100')
    print('(12 > 10) and True')
    print('I am here to learn "python"')


# =========================================================================
# QUESTION 2: Dollar pattern
# =========================================================================
def ppa_q2():
    """
    Q2. Print the following pattern.

    ```text
    $
    $ $
    $ $ $
    $ $ $ $
    $ $ $ $ $
    ```

    Note: There is a single space between two `$`.
    """
    print('$')
    print('$ $')
    print('$ $ $')
    print('$ $ $ $')
    print('$ $ $ $ $')


# =========================================================================
# QUESTION 3: Wrap the string with !
# =========================================================================
def ppa_q3():
    """
    Q3. Accept a string as input. Make a copy of this string. Insert the exclamation mark (`!`) before and
    after the copy and print this final string to the console.

    Note: The PDF lists the output of input 123567 as !1234567! (a typo); the correct output is !123567!.

    Example 1
    Input:
        cool
    Output:
        !cool!

    Example 2
    Input:
        123567
    Output:
        !123567!
    """
    string = input()
    output = '!' + string + '!'
    print(output)


# =========================================================================
# QUESTION 4: Quotient of 3^35
# =========================================================================
def ppa_q4():
    """
    Q4. Accept an integer `x` as input. Find the quotient when $3^{35}$ is divided by `x` and print the output.

    Example 1
    Input:
        10
    Output:
        5003154509899970

    Example 2
    Input:
        100
    Output:
        500315450989997
    """
    x = int(input())
    print(3 ** 35 // x)


# =========================================================================
# QUESTION 5: Remove first and last letters
# =========================================================================
def ppa_q5():
    """
    Q5. Accept a string as input. Print the string obtained by removing the first and last letters.
    For example, for the input `peace` the output is `eac`.

    Assume that there will be at least three characters in the input string.

    Example 1
    Input:
        Rain
    Output:
        ai

    Example 2
    Input:
        abcdefg
    Output:
        bcdef
    """
    string = input()
    output = string[1:-1]
    print(output)


# =========================================================================
# SELF CHECK
# =========================================================================

if __name__ == "__main__":
    check('PPA Question 1', ppa_q1, [
        ('', '89074562\nHii!!\n$$Howareyou??\n10*10 = 100\n(12 > 10) and True\nI am here to learn "python"'),
    ])
    check('PPA Question 2', ppa_q2, [
        ('', """$
$ $
$ $ $
$ $ $ $
$ $ $ $ $"""),
    ])
    check('PPA Question 3', ppa_q3, [
        ('cool', '!cool!'),
        ('123567', '!123567!'),
        ('a', '!a!'),
        ('!', '!!!'),
    ])
    check('PPA Question 4', ppa_q4, [
        ('10', '5003154509899970'),
        ('100', '500315450989997'),
        ('300', '166771816996665'),
        ('2', '25015772549499853'),
    ])
    check('PPA Question 5', ppa_q5, [
        ('Rain', 'ai'),
        ('abcdefg', 'bcdef'),
        ('12345', '234'),
        ('aaaaa', 'aaa'),
    ])
    print("All Week 1 PPA checks passed!")
