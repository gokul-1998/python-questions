"""
WEEK 3 - PRACTICE PROGRAMMING ASSIGNMENT (PPA)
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
# QUESTION 1: Divisible by 12 and 13
# =========================================================================
def ppa_q1():
    """
    Q1. Write a program to print the numbers which are divisible by both 12 and 13 in the range [1000 - 2000]
    (both included), one number per line.
    """
    for i in range(1000, 2001, 1):
        if i % 12 == 0 and i % 13 == 0:
            print(i)


# =========================================================================
# QUESTION 2: Sum of digits
# =========================================================================
def ppa_q2():
    """
    Q2. Write a program to find the sum of the digits of the number got from the user.

    Example 1
    Input:
        123456
    Output:
        21

    Example 2
    Input:
        67127
    Output:
        23

    Example 3
    Input:
        182638
    Output:
        28
    """
    n = int(input())
    total = 0
    while n > 0:
        total = total + n % 10
        n = n // 10
    print(total)


# =========================================================================
# QUESTION 3: Sum of primes up to n
# =========================================================================
def ppa_q3():
    """
    Q3. Write a program to find the sum of all prime numbers between 1 and `n`, where `n` is a positive integer
    taken from the user.

    Example 1
    Input:
        10
    Output:
        17

    Example 2
    Input:
        100
    Output:
        1060
    """
    total = 0
    n = int(input())
    if n == 0 or n == 1:
        total = 0
    if n == 2:
        total = 2
    for i in range(2, n):
        for j in range(2, i):
            if i % j == 0:
                break
        else:
            total = total + i
    print(total)


# =========================================================================
# QUESTION 4: Star pattern
# =========================================================================
def ppa_q4():
    """
    Q4. Write a Python program to print the following pattern. The number of `*` in the first line is taken
    from the user input (an odd number). The example is given for the user input `15`.

    ```text
    ***************
    **     *     **
    * *    *    * *
    *  *   *   *  *
    *   *  *  *   *
    *    * * *    *
    *     ***     *
    ***************
    *     ***     *
    *    * * *    *
    *   *  *  *   *
    *  *   *   *  *
    * *    *    * *
    **     *     **
    ***************
    ```

    Example 1
    Input:
        13
    Output:
        *************
        **    *    **
        * *   *   * *
        *  *  *  *  *
        *   * * *   *
        *    ***    *
        *************
        *    ***    *
        *   * * *   *
        *  *  *  *  *
        * *   *   * *
        **    *    **
        *************

    Example 2
    Input:
        5
    Output:
        *****
        *****
        *****
        *****
        *****
    """
    n = int(input())
    i = 0
    while i < n:
        j = 0
        while j < n:
            if i == j or i + j == n - 1 or j == n // 2 or i == n // 2 or i == 0 or i == n - 1 or j == 0 or j == n - 1:
                print('*', sep='', end='')
            else:
                print(' ', sep='', end='')
            j = j + 1
        i = i + 1
        print()


# =========================================================================
# QUESTION 5: x^4 + y^3 = z^2
# =========================================================================
def ppa_q5():
    """
    Q5. Write a Python program to print all the combinations that satisfy $x^4 + y^3 = z^2$, where:
    1. $x$, $y$ and $z$ should be distinct, positive and less than `n` obtained from the user.
    2. $x < y < z$
    3. The output should be printed in the ascending order of $x$ (print `x y z` on each line).

    Hint: Use nested loops.

    Example 1
    Input:
        100
    Output:
        1 2 3
        5 6 29
        6 9 45
        7 15 76

    Example 2
    Input:
        10
    Output:
        1 2 3
    """
    n = int(input())
    for i in range(1, n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if i ** 4 + j ** 3 == k ** 2:
                    print(i, j, k)


# =========================================================================
# QUESTION 6: Remove characters of first string
# =========================================================================
def ppa_q6():
    """
    Q6. Accept two strings from the user and remove all characters from the second string which are
    present in the first string. Print the resulting second string.

    (In the third example the first line is an empty string.)

    Example 1
    Input:
        aeiou
        this is python program
    Output:
        ths s pythn prgrm

    Example 2
    Input:
        lo
        hello python
    Output:
        he pythn

    Example 3
    Input:

        hello python
    Output:
        hello python
    """
    string1 = input()
    string2 = input()
    temp = ''
    for i in range(0, len(string1)):
        for j in range(0, len(string2)):
            if string1[i] == string2[j]:
                continue
            else:
                temp = temp + string2[j]
        string2, temp = temp, ""
    print(string2)


# =========================================================================
# SELF CHECK
# =========================================================================

if __name__ == "__main__":
    check('PPA Question 1', ppa_q1, [
        ('', """1092
1248
1404
1560
1716
1872"""),
    ])
    check('PPA Question 2', ppa_q2, [
        ('123456', '21'),
        ('67127', '23'),
        ('182638', '28'),
        ('000000', '0'),
        ('111111', '6'),
        ('1996', '25'),
    ])
    check('PPA Question 3', ppa_q3, [
        ('10', '17'),
        ('100', '1060'),
        ('124', '1593'),
        ('0', '0'),
        ('1', '0'),
    ])
    check('PPA Question 4', ppa_q4, [
        ('13', """*************
**    *    **
* *   *   * *
*  *  *  *  *
*   * * *   *
*    ***    *
*************
*    ***    *
*   * * *   *
*  *  *  *  *
* *   *   * *
**    *    **
*************"""),
        ('5', """*****
*****
*****
*****
*****"""),
        ('3', """***
***
***"""),
        ('1', '*'),
        ('9', """*********
**  *  **
* * * * *
*  ***  *
*********
*  ***  *
* * * * *
**  *  **
*********"""),
    ])
    check('PPA Question 5', ppa_q5, [
        ('100', """1 2 3
5 6 29
6 9 45
7 15 76"""),
        ('10', '1 2 3'),
        ('73', """1 2 3
5 6 29
6 9 45"""),
        ('200', """1 2 3
5 6 29
6 9 45
7 15 76
8 32 192
9 27 162"""),
    ])
    check('PPA Question 6', ppa_q6, [
        ("""aeiou
this is python program""", 'ths s pythn prgrm'),
        ("""lo
hello python""", 'he pythn'),
        ("""
hello python""", 'hello python'),
        ("""abcdefghijkl
abcdmnop""", 'mnop'),
        ("""@.
abc@onlinedegree.iitm.ac.in""", 'abconlinedegreeiitmacin'),
        ("""abcdef
ijklmn""", 'ijklmn'),
    ])
    print("All Week 3 PPA checks passed!")
