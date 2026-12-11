"""
WEEK 5 - GRADED PROGRAMMING ASSIGNMENT (GrPA)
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
# QUESTION 1: Perfect number
# =========================================================================
def perfect_number(num):
    total = 0
    if num < 2:
        return False
    for x in range(1, num):
        if num % x == 0:
            total += x
    return total == num


# hidden driver code from the portal: reads input, calls the function, prints
GRPA_Q1_DRIVER = '''
print(perfect_number(int(input())))
'''


def grpa_q1():
    """
    Q1. A perfect number is a positive integer that is equal to the sum of its proper positive divisors
    (excluding itself). Fill the body of the function `perfect_number` to check whether an input integer
    is perfect or not. It should return the boolean literal `True` if the number is perfect. Otherwise, it
    should return `False`.

    Note
    - You don't need to accept the input from the user or print the output to the console. This is done
      by the hidden driver code (shown in the notebook check cell).
    - You only need to fill in the body of the function.

    Example 1
    Input:
        8
    Output:
        False

    Example 2
    Input:
        28
    Output:
        True
    """
    exec(GRPA_Q1_DRIVER, globals())


# =========================================================================
# QUESTION 2: Forum user badge
# =========================================================================
def user_score(read_count, reply_count, new_post_count):
    score = read_count * 1 + reply_count * 3 + new_post_count * 5
    if score > 50:
        return "Leader"
    else:
        return "Basic"


# hidden driver code from the portal: reads input, calls the function, prints
GRPA_Q2_DRIVER = '''
read_count, reply_count, new_post_count = input().split(",")
print(user_score(int(read_count), int(reply_count), int(new_post_count)))
'''


def grpa_q2():
    """
    Q2. You are a forum admin. You wish to find out the total score of each user using the scoring logic
    given below. If the user scores more than 50, then the user is given a `Leader` badge, otherwise a
    `Basic` badge is given.

    | Action | Points |
    |---|---|
    | read a post | 1 |
    | replied to a post | 3 |
    | created a new post | 5 |

    Implement the body of the function `user_score`. The function accepts 3 integer arguments:
    `read_count, reply_count, new_post_count`. It calculates the score based on these counts
    and returns `Leader` or `Basic`.

    Input format (read by the driver code): one line `read_count,reply_count,new_post_count`.

    Note
    - You don't need to accept the input from the user or print the output to the console. This is done
      by the hidden driver code (shown in the notebook check cell).
    - You only need to fill in the body of the function.

    Example 1
    Input:
        1,1,1
    Output:
        Basic

    Example 2
    Input:
        10,10,10
    Output:
        Leader
    """
    exec(GRPA_Q2_DRIVER, globals())


# =========================================================================
# QUESTION 3: Leap year
# =========================================================================
def check_leap_year(year):
    if (year % 400 == 0) or (year % 100 != 0 and year % 4 == 0):
        return True
    else:
        return False


# hidden driver code from the portal: reads input, calls the function, prints
GRPA_Q3_DRIVER = '''
print(check_leap_year(int(input())))
'''


def grpa_q3():
    """
    Q3. In the Gregorian calendar, a leap year has a total of 366 days instead of the usual 365 as a result
    of adding an extra day (February 29) to the year. This calendar was introduced in 1582 to replace
    the flawed Julian Calendar. The criteria below are used to determine if a year is a leap year or not:
    - If a year is divisible by 100, then it is a leap year only if it is also divisible by 400.
    - If a year is not divisible by 100, then it is a leap year if it is divisible by 4.

    Implement the body of the function `check_leap_year`. The function takes any year from 1600 to 9999
    (endpoints included) and should return `True` when the year is a leap year, otherwise `False`.

    Note
    - You don't need to accept the input from the user or print the output to the console. This is done
      by the hidden driver code (shown in the notebook check cell).
    - You only need to fill in the body of the function.

    Example 1
    Input:
        2020
    Output:
        True

    Example 2
    Input:
        2021
    Output:
        False
    """
    exec(GRPA_Q3_DRIVER, globals())


# =========================================================================
# QUESTION 4: Magic square
# =========================================================================
def is_magic(mat):
    m = len(mat)
    d1sum, d2sum = 0, 0
    # (i, i) goes from top-left -> bottom-right
    # (i, m - i - 1) goes from top-right -> bottom-left
    for i in range(m):
        d1sum += mat[i][i]
        d2sum += mat[i][m - i - 1]
    if not (d1sum == d2sum):
        return 'NO'
    # row-sum and column-sum
    for i in range(m):
        rsum, csum = 0, 0
        for j in range(m):
            rsum += mat[i][j]
            csum += mat[j][i]
        if not (rsum == csum == d1sum):
            return 'NO'
    return 'YES'


# hidden driver code from the portal: reads input, calls the function, prints
GRPA_Q4_DRIVER = '''
m = int(input())
mat = []
for i in range(m):
    mat.append([])
    for num in input().split():
        mat[i].append(int(num))

print(is_magic(mat))
'''


def grpa_q4():
    """
    Q4. An $n \\times n$ square matrix of positive integers is called a magic square if the following sums are equal:
    - row-sum: sum of numbers in every row; there are $n$ such values, one for each row
    - column-sum: sum of numbers in every column; there are $n$ such values, one for each column
    - diagonal-sum: sum of numbers in both the main diagonals; there are two values

    There are $2n + 2$ values involved. All these values must be the same for the matrix to be a magic square.

    **Task**

    Write a function `is_magic` that accepts a matrix as input and returns `YES` if it is a magic square
    and `NO` if it isn't one.

    Input format (read by the driver code): the first line has the dimension $n$ of the matrix; the next
    $n$ lines are sequences of space-separated integers.

    Note
    - You don't need to accept the input from the user or print the output to the console. This is done
      by the hidden driver code (shown in the notebook check cell).
    - You only need to fill in the body of the function.

    Example 1
    Input:
        2
        1 2
        2 1
    Output:
        NO

    Example 2
    Input:
        3
        4 9 2
        3 5 7
        8 1 6
    Output:
        YES
    """
    exec(GRPA_Q4_DRIVER, globals())


# =========================================================================
# QUESTION 5: Numbers on the blackboard
# =========================================================================
def process():
    # there will be at least one number on the board
    while True:
        n1 = board_min()          # extract the minimum number
        board_erase(n1)
        if board_isEmpty():       # board empty -> job done
            return n1
        n2 = board_min()          # one more number is there
        board_erase(n2)
        board_write(abs(n1 - n2)) # write the difference and loop back


# hidden driver code from the portal: reads input, calls the function, prints
GRPA_Q5_DRIVER = '''
def board_isEmpty():
    return l == []

def board_write(num):
    l.append(num)

def board_erase(num):
    l.remove(num)

def board_min():
    return min(l)

test_cases = [[1, 2, 3, 4, 5],
              [2, 4, 6, 8],
              [100],
              [120, 90],
              [10, 30, -4, -90, 100, 39, -4, 1, 10]]

l = list(test_cases[int(input()) - 1])
paper = process()
assert l == [], "the board was not wiped clean"
print(paper)
'''


def grpa_q5():
    """
    Q5. $n$ integers are written on a blackboard in a classroom. Consider the following process:
    - Head to the board and pick the two smallest integers from it.
    - Make a note of them in your head and then erase the two numbers from the board.
    - Find the absolute value of their difference and write the result on the board.

    Repeat the whole process again. Keep doing it until only one number is left on the board. Write
    this number down on a piece of paper and erase the board. If there is only one number to begin
    with, all other operations can be avoided: just record this number on paper and erase it from the board.

    **Assumptions**
    - There will be at least one number on the board to begin with.
    - The board should be empty after the process is complete.

    **Task**

    The following functions are given to you (they are in the hidden driver code) and you don't have to write them:
    - `board_isEmpty()`: returns `True` if the board is empty and `False` otherwise
    - `board_write(num)`: writes `num` on the board
    - `board_erase(num)`: erases `num` from the board
    - `board_min()`: returns the minimum number on the board; doesn't erase it

    Write a function named `process` that executes this process using the functions above and returns
    the number on the piece of paper.

    **Input / Output:** the input is only the test-case number (the numbers on the board are hidden). The
    output is the number written on the paper. The driver also checks that the board was wiped clean.

    **Hint:** the first test case has `1, 2, 3, 4, 5` on the board. Numbers on the board at the start of each
    iteration: `1,2,3,4,5` -> `1,3,4,5` -> `2,4,5` -> `2,5` -> `3` -> (empty). Answer: `3`.

    Example 1
    Input:
        1
    Output:
        3

    Example 2
    Input:
        2
    Output:
        4
    """
    exec(GRPA_Q5_DRIVER, globals())


# =========================================================================
# SELF CHECK
# =========================================================================

if __name__ == "__main__":
    check('GRPA Question 1', grpa_q1, [
        ('8', 'False'),
        ('28', 'True'),
        ('496', 'True'),
        ('8128', 'True'),
        ('1', 'False'),
        ('-1', 'False'),
    ])
    check('GRPA Question 2', grpa_q2, [
        ('1,1,1', 'Basic'),
        ('10,10,10', 'Leader'),
        ('0,0,0', 'Basic'),
        ('50,0,0', 'Basic'),
        ('0,16,0', 'Basic'),
        ('0,0,10', 'Basic'),
        ('51,0,0', 'Leader'),
        ('0,17,0', 'Leader'),
        ('1,0,10', 'Leader'),
    ])
    check('GRPA Question 3', grpa_q3, [
        ('2020', 'True'),
        ('2021', 'False'),
        ('1900', 'False'),
        ('2100', 'False'),
        ('2000', 'True'),
        ('9999', 'False'),
    ])
    check('GRPA Question 4', grpa_q4, [
        ("""2
1 2
2 1""", 'NO'),
        ("""3
4 9 2
3 5 7
8 1 6""", 'YES'),
        ("""4
2 16 13 3
11 5 8 10
7 9 12 6
14 4 1 15""", 'YES'),
        ("""3
1 2 3
4 5 6
7 8 9""", 'NO'),
        ("""2
1 1
1 1""", 'YES'),
    ])
    check('GRPA Question 5', grpa_q5, [
        ('1', '3'),
        ('2', '4'),
        ('3', '100'),
        ('4', '30'),
        ('5', '28'),
    ])
    print("All Week 5 GRPA checks passed!")
