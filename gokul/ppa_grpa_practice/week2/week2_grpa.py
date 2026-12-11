"""
WEEK 2 - GRADED PROGRAMMING ASSIGNMENT (GrPA)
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
# QUESTION 1: Right triangle check
# =========================================================================
def grpa_q1():
    """
    Q1. Accept three positive integers as input from the user and check if they form the sides of a right
    triangle. Print `YES` if they form one, and `NO` if they do not.

    The input will have three lines, with one integer on each line.
    The output will be a single line containing one of these two strings: `YES` or `NO`.

    Example 1
    Input:
        1
        2
        3
    Output:
        NO

    Example 2
    Input:
        3
        4
        5
    Output:
        YES
    """
    x = int(input())
    y = int(input())
    z = int(input())
    if x >= y and x >= z:
        z, x = x, z
    elif y >= x and y >= z:
        z, y = y, z
    if x ** 2 + y ** 2 == z ** 2:
        print('YES')
    else:
        print('NO')


# =========================================================================
# QUESTION 2: Time of the day
# =========================================================================
def grpa_q2():
    """
    Q2. Accept an integer between 0 and 23 (both endpoints included) from the user and print what time
    of the day it is. Use the following table for reference. If the time is outside this range, print the
    string `INVALID`.

    | Input | Output |
    |---|---|
    | less than 0 | INVALID |
    | 0 to 5 | NIGHT |
    | 6 to 11 | MORNING |
    | 12 to 17 | AFTERNOON |
    | 18 to 23 | EVENING |
    | greater than 23 | INVALID |

    Example 1
    Input:
        3
    Output:
        NIGHT

    Example 2
    Input:
        14
    Output:
        AFTERNOON
    """
    t = int(input())
    if 0 <= t <= 5:
        print('NIGHT')
    elif 6 <= t <= 11:
        print('MORNING')
    elif 12 <= t <= 17:
        print('AFTERNOON')
    elif 18 <= t <= 23:
        print('EVENING')
    else:
        print('INVALID')


# =========================================================================
# QUESTION 3: EvenOdd meeting
# =========================================================================
def grpa_q3():
    """
    Q3. EvenOdd is a tech startup. Each employee at the startup is given an employee id which is a unique
    positive integer. On one warm Sunday evening, five employees of the company come together for
    a meeting and sit at a circular table (employee 1 next to 2, 2 next to 3, ..., 5 next to 1).

    The employees follow a strange convention. They will continue the meeting only if the following
    condition is satisfied:
    - The sum of the employee-ids of every two adjacent employees at the table must be an even number.

    They are so lazy that they won't move around to satisfy the above condition. If the current seating
    plan doesn't satisfy the condition, the meeting will be canceled. You are given the employee-id of
    all five employees. Your task is to decide if the meeting happened or not.

    The input will be five lines, each line containing an integer. The i-th line will have the employee-id of employee i.
    The output will be a single line containing one of these two strings: `YES` or `NO`.

    Example 1
    Input:
        1
        2
        3
        4
        5
    Output:
        NO

    Example 2
    Input:
        2
        4
        6
        8
        10
    Output:
        YES
    """
    e1 = int(input())
    e2 = int(input())
    e3 = int(input())
    e4 = int(input())
    e5 = int(input())
    if (e1 + e2) % 2 != 0:
        print('NO')
    elif (e2 + e3) % 2 != 0:
        print('NO')
    elif (e3 + e4) % 2 != 0:
        print('NO')
    elif (e4 + e5) % 2 != 0:
        print('NO')
    elif (e5 + e1) % 2 != 0:
        print('NO')
    else:
        print('YES')


# =========================================================================
# QUESTION 4: Vowels present
# =========================================================================
def grpa_q4():
    """
    Q4. Write a program to find which vowels are present in the input string. Print the vowels in lexical /
    dictionary order (lower case). If there are no vowels, print an empty line.

    Example 1
    Input:
        "Moon flowers bloom only at night, closing during the day."
    Output:
        aeiou

    Example 2
    Input:
        "1 Yard (yd) = 3 feet (ft)."
    Output:
        ae
    """
    input_string = input().lower()
    vowels = ""
    if "a" in input_string:
        vowels += "a"
    if "e" in input_string:
        vowels += "e"
    if "i" in input_string:
        vowels += "i"
    if "o" in input_string:
        vowels += "o"
    if "u" in input_string:
        vowels += "u"
    print(vowels)


# =========================================================================
# QUESTION 5: Younger of two persons
# =========================================================================
def grpa_q5():
    """
    Q5. You are given the date of birth of two persons, not necessarily from the same family. The task is
    to find the younger of the two. If both of them share the same date of birth, then print the person
    whose name comes first in alphabetical order. If both the names start with the same letter then
    compare the next letter of the names and so on.

    The input will have four lines. The first two lines correspond to the first person, while the last
    two lines correspond to the second person. The first line for both the persons contains the name
    and the second line contains the date of birth in `DD-MM-YYYY` format.

    The output will be the name of the younger of the two.

    Example 1
    Input:
        Harsh
        10-03-1990
        Sparsh
        18-12-1987
    Output:
        Harsh

    Example 2
    Input:
        Harsh
        18-01-2000
        Sparsh
        18-03-2000
    Output:
        Sparsh
    """
    name1 = input()
    dob1 = input()
    name2 = input()
    dob2 = input()

    # change the dob to YYYY-MM-DD format so that string comparison works
    dob1 = dob1[6:] + '-' + dob1[3:5] + '-' + dob1[:2]
    dob2 = dob2[6:] + '-' + dob2[3:5] + '-' + dob2[:2]

    if dob1 > dob2:
        print(name1)
    elif dob1 < dob2:
        print(name2)
    else:
        if name1 < name2:
            print(name1)
        else:
            print(name2)


# =========================================================================
# QUESTION 6: Password validation
# =========================================================================
def grpa_q6():
    """
    Q6. Write a Python program to validate the password given by the user based on the following conditions:
    1. It should be at least 8 and at most 32 characters.
    2. It should start with an uppercase or lowercase alphabet.
    3. It can contain numbers.
    4. It can contain the characters `!`, `@`, `#`, `$`, `%`, `^`, `&`, `_`, `*` and `.`
    5. It should not have the characters `/`, `\\`, `=`, `'`, `"` and spaces.

    Print `True` if the password is valid, otherwise print `False`.

    Example 1
    Input:
        abcd1234
    Output:
        True

    Example 2
    Input:
        pass/word
    Output:
        False
    """
    pw, valid = input(), False
    # condition 1
    if 8 <= len(pw) <= 32:
        # condition 2
        if 'a' <= pw[0] <= 'z' or 'A' <= pw[0] <= 'Z':
            # condition 5
            if not ('/' in pw or '\\' in pw or '=' in pw or "'" in pw or '"' in pw or ' ' in pw):
                valid = True
    print(valid)
    # Conditions 3 and 4 only say what the password CAN contain,
    # so only conditions 1, 2 and 5 need to be checked.


# =========================================================================
# SELF CHECK
# =========================================================================

if __name__ == "__main__":
    check('GRPA Question 1', grpa_q1, [
        ("""1
2
3""", 'NO'),
        ("""3
4
5""", 'YES'),
        ("""8
1
5""", 'NO'),
        ("""12
13
5""", 'YES'),
        ("""80
39
89""", 'YES'),
        ("""32
60
68""", 'YES'),
        ("""2
1
8""", 'NO'),
    ])
    check('GRPA Question 2', grpa_q2, [
        ('3', 'NIGHT'),
        ('14', 'AFTERNOON'),
        ('9', 'MORNING'),
        ('24', 'INVALID'),
        ('12', 'AFTERNOON'),
        ('-1', 'INVALID'),
        ('19', 'EVENING'),
    ])
    check('GRPA Question 3', grpa_q3, [
        ("""1
2
3
4
5""", 'NO'),
        ("""2
4
6
8
10""", 'YES'),
        ("""1
101
3
303
5""", 'YES'),
        ("""60
98
1738
52
48""", 'YES'),
        ("""1
10
3
30
5""", 'NO'),
        ("""1
11
111
1111
11110""", 'NO'),
    ])
    check('GRPA Question 4', grpa_q4, [
        ('"Moon flowers bloom only at night, closing during the day."', 'aeiou'),
        ('"1 Yard (yd) = 3 feet (ft)."', 'ae'),
        ('Education', 'aeiou'),
        ('Summer is coming', 'eiou'),
        ('Python politely said hi to JAVA', 'aeio'),
        ('bcd xyz pqrs', ''),
    ])
    check('GRPA Question 5', grpa_q5, [
        ("""Harsh
10-03-1990
Sparsh
18-12-1987""", 'Harsh'),
        ("""Harsh
18-01-2000
Sparsh
18-03-2000""", 'Sparsh'),
        ("""Neha
01-01-2001
Priya
01-01-2001""", 'Neha'),
        ("""David
29-02-2004
Jerold
28-02-2004""", 'David'),
        ("""Abdul
05-07-2001
Raja
05-09-2001""", 'Raja'),
        ("""Srivatsan
31-01-1932
Guru
19-11-2001""", 'Guru'),
    ])
    check('GRPA Question 6', grpa_q6, [
        ('abcd1234', 'True'),
        ('pass/word', 'False'),
        ('no_password', 'True'),
        ('pythonIsSlowerInCompilationThanCPlusPlusandJava', 'False'),
        ("rajesh'sBikeisBlack", 'False'),
        ('never say never', 'False'),
        ('giveA"Quote"', 'False'),
    ])
    print("All Week 2 GRPA checks passed!")
