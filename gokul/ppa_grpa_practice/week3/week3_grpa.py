"""
WEEK 3 - GRADED PROGRAMMING ASSIGNMENT (GrPA)
Topics: for and while loops, range(), nested loops, break / continue, for-else, loops over strings, prime numbers, patterns

Each function = one question. The docstring is the question, the body is the
reference solution (the same code you would submit on the portal, wrapped in a
function). Run this file to self-check every solution against all test cases.
Practice notebook: week3_practice.ipynb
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
# QUESTION 1: Sum of series
# =========================================================================
def grpa_q1():
    """
    Q1. Write a program to find the sum of the following series up to `n` terms:

    $$1 + (1 + 2) + (1 + 2 + 3) + \\dots + (1 + 2 + \\dots + n)$$

    Example 1
    Input:
        3
    Output:
        10

    Example 2
    Input:
        5
    Output:
        35
    """
    n = int(input())
    total = 0
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            total = total + j
    print(total)


# =========================================================================
# QUESTION 2: Prime factors
# =========================================================================
def grpa_q2():
    """
    Q2. Write a program to find all the prime factors of a number taken as input from the user and print them
    in ascending order, one per line. Assume the input is a positive integer greater than or equal to 2.

    Example 1
    Input:
        15
    Output:
        3
        5

    Example 2
    Input:
        79
    Output:
        79

    Example 3
    Input:
        78
    Output:
        2
        3
        13
    """
    n = int(input())
    if n == 2:
        print(2)
    if n > 2:
        for i in range(2, n + 1):
            if n % i == 0:
                for j in range(2, i):
                    if i % j == 0:
                        break
                else:
                    print(i)


# =========================================================================
# QUESTION 3: Sort the letters
# =========================================================================
def grpa_q3():
    """
    Q3. Accept a string as an input from the user, convert it to lower case and print its letters in ascending
    order using loops.

    Note: Ignore non-alphabetic characters in the output.

    Example 1
    Input:
        Bharatanatyam
    Output:
        aaaaabhmnrtty

    Example 2
    Input:
        monty python
    Output:
        hmnnoopttyy
    """
    text = input().lower()
    length = len(text)
    output_string = ""
    for char in "abcdefghijklmnopqrstuvwxyz":
        for i in range(0, length):
            if char == text[i]:
                output_string += char
    print(output_string)


# =========================================================================
# QUESTION 4: Characters at prime indices
# =========================================================================
def grpa_q4():
    """
    Q4. Accept a string from the user and display the characters located at prime indices (2, 3, 5, 7, ...)
    of the given string, one per line.

    Example 1
    Input:
        hellopython
    Output:
        l
        l
        p
        t

    Example 2
    Input:
        this is python program
    Output:
        i
        s
        i

        h
        n
        o
        r
    """
    st = input()
    length = len(st)
    for i in range(2, length):
        count = 0
        for j in range(2, i):
            if i % j == 0:
                count = count + 1
        if count == 0:
            print(st[i])


# =========================================================================
# QUESTION 5: Valid phone number
# =========================================================================
def grpa_q5():
    """
    Q5. Accept a phone number from the user as a string. A valid phone number should satisfy the following constraints:
    - The number should start with 6, 7, 8 or 9.
    - The length of the number should be 10 (digits only).
    - The number should not have any digit repeated more than 5 times in a consecutive manner.
    - The number should not have any digit more than 7 times.

    Print `valid` or `invalid`.

    Example 1
    Input:
        9852546666
    Output:
        valid

    Example 2
    Input:
        0984587558
    Output:
        invalid

    Example 3
    Input:
        85425@6558
    Output:
        invalid
    """
    number = input()
    valid = True
    if len(number) == 10 and number.isdigit() == True and number[0] in '6789':
        for digit_index in range(0, 5):
            count = number.count(number[digit_index])
            if count > 7:
                valid = False
                break
            if 6 * number[digit_index] in number:
                valid = False
                break
    else:
        valid = False
    if valid == True:
        print("valid")
    else:
        print('invalid')


# =========================================================================
# SELF CHECK
# =========================================================================

if __name__ == "__main__":
    check('GRPA Question 1', grpa_q1, [
        ('3', '10'),
        ('5', '35'),
        ('0', '0'),
        ('10', '220'),
        ('234', '2162940'),
        ('1', '1'),
    ])
    check('GRPA Question 2', grpa_q2, [
        ('15', """3
5"""),
        ('79', '79'),
        ('78', """2
3
13"""),
        ('1234', """2
617"""),
        ('6217', '6217'),
        ('517', """11
47"""),
        ('2', '2'),
    ])
    check('GRPA Question 3', grpa_q3, [
        ('Bharatanatyam', 'aaaaabhmnrtty'),
        ('monty python', 'hmnnoopttyy'),
        ('bharatanatyam', 'aaaaabhmnrtty'),
        ('montypython', 'hmnnoopttyy'),
        ('101 @#$%&', ''),
        ('James Bond Agent 007', 'aabdeegjmnnost'),
    ])
    check('GRPA Question 4', grpa_q4, [
        ('hellopython', """l
l
p
t"""),
        ('this is python program', """i
s
i

h
n
o
r"""),
        ('abcdefghijklmnopqrstuvwxyz', """c
d
f
h
l
n
r
t
x"""),
        ('0123456789', """2
3
5
7"""),
        ('abcdefghijkl', """c
d
f
h
l"""),
    ])
    check('GRPA Question 5', grpa_q5, [
        ('9852546666', 'valid'),
        ('0984587558', 'invalid'),
        ('85425@6558', 'invalid'),
        ('8181818181', 'valid'),
        ('587888888', 'invalid'),
        ('8988899998', 'valid'),
        ('9898999999', 'invalid'),
        ('8989.89898', 'invalid'),
        ('9999987999', 'invalid'),
    ])
    print("All Week 3 GRPA checks passed!")
