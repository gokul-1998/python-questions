"""
WEEK 4 - PRACTICE PROGRAMMING ASSIGNMENT (PPA)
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
# QUESTION 1: Electricity bill
# =========================================================================
def ppa_q1():
    """
    Q1. Accept electricity units as a positive integer from the user and write a program to print the total bill
    amount according to the following criteria (slab-wise, like an income-tax slab):

    | Units | Cost per unit (Rs) |
    |---|---|
    | 0 to 100 | 0 |
    | 101 to 200 | 5 |
    | 201 to 500 | 8 |
    | 501 and above | 10 |

    Example 1
    Input:
        75
    Output:
        0

    Example 2
    Input:
        150
    Output:
        250

    Example 3
    Input:
        250
    Output:
        900
    """
    units = int(input())
    bill = 0
    if units > 500:            # units are greater than 500
        bill += 5 * 100 + 300 * 8 + (units - 500) * 10
    elif units > 200:          # units are 201 to 500
        bill += 5 * 100 + (units - 200) * 8
    elif units > 100:          # units are 101 to 200
        bill += 5 * (units - 100)
    else:                      # units are 0 to 100
        pass
    print(bill)


# =========================================================================
# QUESTION 2: Balanced brackets
# =========================================================================
def ppa_q2():
    """
    Q2. Write a program to accept a string from the user that contains `(`, `)`, `{`, `}` and `[`, `]` in it.
    Print `True` if all the brackets are opened and closed properly. Otherwise print `False`.

    Note: `{}[]()` are the opening and closing brackets which need to be verified. All the opening
    brackets should be closed with the same type of closing bracket (in the right order).

    Example 1
    Input:
        (jhdhd}(sdddd){)
    Output:
        False

    Example 2
    Input:
        [{(sa]sa(aaa)}
    Output:
        False

    Example 3
    Input:
        []{{}()}[{()}]
    Output:
        True
    """
    s = input()
    o = '({['     # opening brackets
    c = ')}]'     # closing bracket for the opening bracket at the same index
    b = ''        # stack of the brackets opened so far
    match = True
    for i in s:
        if i in o:
            b = b + i
        if i in c:
            # o[c.index(i)] is the matching opening bracket; it must be the last one opened
            if o[c.index(i)] in b and o[c.index(i)] == b[-1]:
                b = b[:-1]     # properly closed, remove it
            else:
                match = False
                break
    if len(b) != 0:            # some brackets were never closed
        match = False
    print(match)


# =========================================================================
# QUESTION 3: Mirror encryption
# =========================================================================
def ppa_q3():
    """
    Q3. Accept a string from the user and print the encrypted string according to the following conditions:
    - Each letter should be replaced by the letter at the same position from the reverse of the alphabet:
      `a` is replaced by `z`, `b` by `y`, ..., `y` by `b`, `z` by `a`.
    - Uppercase letters should stay uppercase and lowercase letters should stay lowercase after conversion.
    - Each digit should be replaced by the digit at the same position from the reverse of (0, 1, 2 ... 9):
      `0` is replaced by `9`, `1` by `8`, ..., `8` by `1` and `9` by `0`.
    - A blank space should be replaced by `_` and other characters remain the same.

    Example 1
    Input:
        abcde123
    Output:
        zyxwv876

    Example 2
    Input:
        This is Data Science course
    Output:
        Gsrh_rh_Wzgz_Hxrvmxv_xlfihv

    Example 3
    Input:
        abc@123.com
    Output:
        zyx@876.xln
    """
    message1 = input()
    alp = "abcdefghijklmnopqrstuvwxyz"
    nm = "0123456789"
    message2 = ""
    for i in message1:
        if i.isalpha() == True:
            if i.isupper() == True:
                index = alp.index(i.lower())
                message2 += alp[25 - index].upper()
            else:
                index = alp.index(i)
                message2 += alp[25 - index]
        elif i.isdigit() == True:
            index = nm.index(i)
            message2 += nm[9 - index]
        elif i == " ":
            message2 += "_"
        else:
            message2 += i
    print(message2)


# =========================================================================
# QUESTION 4: Greater than average
# =========================================================================
def ppa_q4():
    """
    Q4. Accept a non-empty list of space-separated positive integers as input from the user and print all
    numbers in the list which are greater than the average, in non-descending order. The output
    format should be a sequence of space-separated integers.

    For example, for the input `5 6 3 2 7 1 4 3` the average is 31 / 8 = 3.875, so the output is `4 5 6 7`.

    Example 1
    Input:
        5 6 3 2 7 1 4 3
    Output:
        4 5 6 7

    Example 2
    Input:
        9 8 7 6 5 4 3 2 1
    Output:
        6 7 8 9

    Example 3
    Input:
        2 2 2 2 2 2 2 3 3 3 3 3
    Output:
        3 3 3 3 3
    """
    n = input().split(" ")
    l = []
    total = 0
    for i in n:
        l.append(int(i))
        total += int(i)
    l.sort()
    average = total / len(n)
    for i in range(len(l)):
        if l[i] > average and i != len(l) - 1:
            print(l[i], end=" ")
        elif l[i] > average and i == len(l) - 1:
            print(l[i])


# =========================================================================
# QUESTION 5: Remove duplicates
# =========================================================================
def ppa_q5():
    """
    Q5. Write a program to accept a non-empty sequence of numbers separated by commas. Print this
    sequence in the same line separated by commas after removing all duplicate values while
    preserving the original order.

    For example, for the input `6,5,9,2,6,9,5` the output is `6,5,9,2`.

    Example 1
    Input:
        6,5,9,2,6,9,5
    Output:
        6,5,9,2

    Example 2
    Input:
        1,2,3,4,5,6,7,8,8,7,6,5,4,3,2,1
    Output:
        1,2,3,4,5,6,7,8
    """
    l1 = input().split(",")
    l2 = []
    l3 = []
    for i in l1:
        l2.append(int(i))
    for i in l2:
        if i not in l3:
            l3.append(i)
    for i in l3[:-1]:
        print(i, end=",")
    print(l3[-1])


# =========================================================================
# QUESTION 6: Rotate the list k times
# =========================================================================
def ppa_q6():
    """
    Q6. A clockwise rotation of a list consists of taking the last element and moving it to the beginning of
    the list. For instance, if we rotate the list `[1, 2, 3, 4, 5]`, we get `[5, 1, 2, 3, 4]`. If we rotate it
    again, we get `[4, 5, 1, 2, 3]`.

    Write a program to accept a non-empty sequence of numbers separated by spaces (first line) and a positive
    integer `k` (second line), and print the list elements in the same line separated by spaces after `k` rotations.

    Example 1
    Input:
        1 2 3 4 5
        3
    Output:
        3 4 5 1 2

    Example 2
    Input:
        9 8 7 6 5 4 3 2 1
        9
    Output:
        9 8 7 6 5 4 3 2 1

    Example 3
    Input:
        2 3 2 3 2 3 2 3
        29
    Output:
        3 2 3 2 3 2 3 2
    """
    seq = input().split(' ')
    l = []
    for i in seq:
        l.append(int(i))
    n = len(l)
    k = int(input()) % n     # rotating n times gives back the same list
    rt = l[0:]
    for i in range(0, n):
        rt[i] = l[i - k]
    for i in range(n - 1):
        print(rt[i], end=" ")
    print(rt[n - 1])


# =========================================================================
# SELF CHECK
# =========================================================================

if __name__ == "__main__":
    check('PPA Question 1', ppa_q1, [
        ('75', '0'),
        ('150', '250'),
        ('250', '900'),
        ('0', '0'),
        ('200', '500'),
        ('300', '1300'),
        ('600', '3900'),
    ])
    check('PPA Question 2', ppa_q2, [
        ('(jhdhd}(sdddd){)', 'False'),
        ('[{(sa]sa(aaa)}', 'False'),
        ('[]{{}()}[{()}]', 'True'),
        ('a{kjjf(ddfffs)hh[f(hh)d]h}d(hhd)', 'True'),
        ('[{{(([[jjhhh]]))}}]', 'True'),
        ('[{{(([[jjhhh]}}]))]][', 'False'),
        ('(({)})', 'False'),
    ])
    check('PPA Question 3', ppa_q3, [
        ('abcde123', 'zyxwv876'),
        ('This is Data Science course', 'Gsrh_rh_Wzgz_Hxrvmxv_xlfihv'),
        ('abc@123.com', 'zyx@876.xln'),
        ('zyxwvutsrqp', 'abcdefghijk'),
        ('@#&^*.()', '@#&^*.()'),
        ('ABCDEF@GHIJK', 'ZYXWVU@TSRQP'),
        ('abcd efgh @ 9876543210', 'zyxw_vuts_@_0123456789'),
    ])
    check('PPA Question 4', ppa_q4, [
        ('5 6 3 2 7 1 4 3', '4 5 6 7'),
        ('9 8 7 6 5 4 3 2 1', '6 7 8 9'),
        ('2 2 2 2 2 2 2 3 3 3 3 3', '3 3 3 3 3'),
        ('5 5 5 5 6 6 6 6 4 4 4 4', '6 6 6 6'),
        ('0 1 3 5 7 9 13 11 10 8 6 4 2', '7 8 9 10 11 13'),
        ('100 50 0 150 200', '150 200'),
        ('1 1 1 1 1 1 1 1 1 2', '2'),
    ])
    check('PPA Question 5', ppa_q5, [
        ('6,5,9,2,6,9,5', '6,5,9,2'),
        ('1,2,3,4,5,6,7,8,8,7,6,5,4,3,2,1', '1,2,3,4,5,6,7,8'),
        ('12,24,35,24,88,120,155,88,120,155', '12,24,35,88,120,155'),
        ('1,2,3,4,5,6,7,8,9,0', '1,2,3,4,5,6,7,8,9,0'),
        ('1,1,1,1,1,2,2,2,2,2,2,2,3,3,3,3,3,3,3,4,4,4,5', '1,2,3,4,5'),
        ('-1,-3,-4,-5,1,2,3,4,5', '-1,-3,-4,-5,1,2,3,4,5'),
    ])
    check('PPA Question 6', ppa_q6, [
        ("""1 2 3 4 5
3""", '3 4 5 1 2'),
        ("""9 8 7 6 5 4 3 2 1
9""", '9 8 7 6 5 4 3 2 1'),
        ("""2 3 2 3 2 3 2 3
29""", '3 2 3 2 3 2 3 2'),
        ("""5 4 3 2 1
1""", '1 5 4 3 2'),
        ("""2 5 6 8 4 9 7 3 1 9 8 6 8
5""", '1 9 8 6 8 2 5 6 8 4 9 7 3'),
        ("""2 2 2 2 2 2 2 2
5""", '2 2 2 2 2 2 2 2'),
        ("""3 4 2 1 5 6 2 1 7 8 2 1 9 0 2 1 -2 -5
95""", '0 2 1 -2 -5 3 4 2 1 5 6 2 1 7 8 2 1 9'),
    ])
    print("All Week 4 PPA checks passed!")
