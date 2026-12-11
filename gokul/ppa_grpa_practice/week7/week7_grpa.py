"""
WEEK 7 - GRADED PROGRAMMING ASSIGNMENT (GrPA)
Topics: dictionaries (mapping, nested dictionaries, merging), enumerate(), building data structures from input, matrices, recursion vs. loops

Each function = one question. The docstring is the question, the body is the
reference solution (the same code you would submit on the portal, wrapped in a
function). Run this file to self-check every solution against all test cases.
Practice notebook: week7_practice.ipynb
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
# QUESTION 1: Digits as words
# =========================================================================
def grpa_q1():
    """
    Q1. Accept an integer as input and print the digits (as lower case words) present in it from left to right.
    Each digit should be printed on a separate line. At the end, print all the digits (as words) in a single
    line without spaces in camel case.

    Example 1
    Input:
        123
    Output:
        one
        two
        three
        oneTwoThree

    Example 2
    Input:
        5440
    Output:
        five
        four
        four
        zero
        fiveFourFourZero
    """
    num = input()
    # dictionary mapping digits to words
    D = {'0': 'zero', '1': 'one', '2': 'two', '3': 'three', '4': 'four',
         '5': 'five', '6': 'six', '7': 'seven', '8': 'eight', '9': 'nine'}
    for digit in num:
        print(D[digit])

    camel = ''
    for index, digit in enumerate(num):
        if index == 0:
            camel += D[digit]                 # first word stays in lower case
        else:
            camel += D[digit].capitalize()    # every other word is capitalized
    print(camel)


# =========================================================================
# QUESTION 2: Students dictionary from input
# =========================================================================
def grpa_q2_answer():
    global TEST_CASE, students
    TEST_CASE = input()
    n = int(input())
    subjects = []
    for word in input().split(','):
        if word == 'id':
            continue                  # ignore the id word
        subjects.append(word)
    students = dict()
    for _ in range(n):
        inp_seq = input().split(',')
        sid = int(inp_seq[0])         # first entry is the student id
        students[sid] = dict()
        for i in range(len(inp_seq[1:])):
            students[sid][subjects[i]] = int(inp_seq[i + 1])


# hidden driver code from the portal: reads input, calls the function, prints
GRPA_Q2_DRIVER = '''
grpa_q2_answer()
expected = {
    'TEST CASE 1': {1: {'sub1': 85, 'sub2': 65, 'sub3': 90}, 2: {'sub1': 100, 'sub2': 56, 'sub3': 34}},
    'TEST CASE 2': {1: {'maths': 10, 'physics': 20, 'chemistry': 30, 'biology': 40, 'compsci': 50},
                    2: {'maths': 60, 'physics': 70, 'chemistry': 80, 'biology': 90, 'compsci': 100},
                    3: {'maths': 100, 'physics': 98, 'chemistry': 38, 'biology': 49, 'compsci': 29},
                    4: {'maths': 100, 'physics': 100, 'chemistry': 100, 'biology': 100, 'compsci': 100},
                    5: {'maths': 78, 'physics': 39, 'chemistry': 98, 'biology': 29, 'compsci': 98}},
    'TEST CASE 3': {1: {'s1': 78, 's2': 45}},
    'TEST CASE 4': {i: {'Maths': 10 * i} for i in range(1, 11)},
}
if students == expected[TEST_CASE]:
    print('CORRECT')
else:
    print('WRONG - your dictionary is:', students)
'''


def grpa_q2():
    """
    Q2. Accept details of a class of students as input from the user and create a dictionary named `students`
    to store the details.

    **Input format**
    - The first line of input is a string that denotes the test case number. Store it in a string variable
      called `TEST_CASE`.
    - The second line of input has the number of students in the class. Call this $n$.
    - The third line of input is a sequence of comma-separated words. The first word is always `id`. The
      remaining words are the names of the subjects taken up by the class.
    - The next $n$ lines have comma-separated numbers. The first number is the student id. The remaining
      numbers are the marks scored by this student in the corresponding subjects.

    Sample input:

    ```text
    TEST CASE 1
    2
    id,sub1,sub2,sub3
    1,85,65,90
    2,100,56,34
    ```

    **Evaluation**

    Do not print anything. Create a dictionary named `students`:
    - Keys are the student ids (integers).
    - The value for each key is another dictionary: keys are subject names (strings) and values are the
      marks scored by the student in that subject (integers).

    For the sample: `{1: {'sub1': 85, 'sub2': 65, 'sub3': 90}, 2: {'sub1': 100, 'sub2': 56, 'sub3': 34}}`

    The checker prints `CORRECT` if `students` matches. Keep the line `global TEST_CASE, students` so that the
    variables are visible outside the function (on the portal they are simply top-level variables).

    Example 1
    Input:
        TEST CASE 1
        2
        id,sub1,sub2,sub3
        1,85,65,90
        2,100,56,34
    Output:
        CORRECT
    """
    exec(GRPA_Q2_DRIVER, globals())


# =========================================================================
# QUESTION 3: Merge two dictionaries
# =========================================================================
def merge(D1, D2, priority):
    # write the code only for priority 'first';
    # for 'second', swap the dictionaries (recursive call)
    if priority == 'second':
        return merge(D2, D1, 'first')
    D = dict()
    for key, value in D1.items():
        D[key] = value
    for key, value in D2.items():
        if key not in D:            # add only the keys that are not common
            D[key] = value
    return D


# hidden driver code from the portal: reads input, calls the function, prints
GRPA_Q3_DRIVER = '''
data = {
    'TEST CASE 1': ({1: 2, 2: 3, 3: 4}, {1: 10, 4: 15, 5: 10}, 'first', {1: 2, 2: 3, 3: 4, 4: 15, 5: 10}),
    'TEST CASE 2': ({1: 2, 2: 3, 3: 4}, {1: 10, 4: 15, 5: 10}, 'second', {1: 10, 2: 3, 3: 4, 4: 15, 5: 10}),
    'TEST CASE 3': ({'a': 1, 'b': 100, 'c': 1000}, {'d': 20, 'e': 1000, 'c': 1234}, 'first',
                    {'a': 1, 'b': 100, 'c': 1000, 'd': 20, 'e': 1000}),
    'TEST CASE 4': ({'a': 1, 'b': 100, 'c': 1000}, {'d': 20, 'e': 1000, 'c': 1234}, 'second',
                    {'a': 1, 'b': 100, 'c': 1234, 'd': 20, 'e': 1000}),
    'TEST CASE 5': ({(0, 1): [1, 2, 3], (1, 2): [4, 5, 6], (3, 4): [1000]},
                    {(0, 1): [5, 6, 7], (1, 2): [10, 11, 12], (5, 6): [1234]}, 'first',
                    {(0, 1): [1, 2, 3], (1, 2): [4, 5, 6], (3, 4): [1000], (5, 6): [1234]}),
    'TEST CASE 6': ({(0, 1): [1, 2, 3], (1, 2): [4, 5, 6], (3, 4): [1000]},
                    {(0, 1): [5, 6, 7], (1, 2): [10, 11, 12], (5, 6): [1234]}, 'second',
                    {(0, 1): [5, 6, 7], (1, 2): [10, 11, 12], (3, 4): [1000], (5, 6): [1234]}),
}
D1, D2, priority, answer = data[input().strip()]
result = merge(dict(D1), dict(D2), priority)
print('CORRECT' if result == answer else f'WRONG - your function returned {result}')
'''


def grpa_q3():
    """
    Q3. Write a function named `merge` that accepts two dictionaries, merges them into a single dictionary,
    and returns the merged dictionary. This is what we mean by merging:
    - The key-value pairs of both dictionaries should be present in the returned dictionary.
    - If a key is common to both dictionaries, the value of this key from only one of the two dictionaries is retained.

    The function `merge` accepts three arguments:
    - `D1`: first dictionary
    - `D2`: second dictionary
    - `priority`: a string that decides which value to keep for a common key:
      - `first`: retain the value from the first dictionary
      - `second`: retain the value from the second dictionary

    The only input is the test case number; the dictionaries are passed to your function by the driver,
    which prints `CORRECT` if your returned dictionary is right.

    Note: you don't need to read input or print the output. The hidden driver code (shown in the
    notebook check cell) reads the input, calls your function and prints the result.
    """
    exec(GRPA_Q3_DRIVER, globals())


# =========================================================================
# QUESTION 4: Keep only the border
# =========================================================================
def grpa_q4():
    """
    Q4. Suppose you have an $m \\times n$ matrix of integers, where $m$ is the number of rows and $n$ is the number of
    columns ($m, n \\ge 2$). Write a program that creates a new $m \\times n$ matrix in which all the elements are
    replaced by zeros except the border elements.

    **Input format**
    - The first line contains a positive integer `m`, the number of rows.
    - The second line contains a positive integer `n`, the number of columns.
    - The next `m` lines each contain a row of `n` elements separated by spaces.

    **Output format**

    Print the matrix row-wise, elements separated by a space, after replacing all elements by zeros except the border elements.

    Example 1
    Input:
        4
        4
        1 2 3 4
        2 3 4 5
        3 4 5 6
        4 5 6 7
    Output:
        1 2 3 4
        2 0 0 5
        3 0 0 6
        4 5 6 7

    Example 2
    Input:
        4
        3
        2 3 4
        2 3 4
        4 6 7
        8 7 5
    Output:
        2 3 4
        2 0 4
        4 0 7
        8 7 5
    """
    def create_matrix(r, c):
        # accept data row-wise from the user and return a 2-D list
        l1 = []
        for _ in range(r):
            l1.append(input().split(' '))
        return l1


    def replace_by_zero(l, r, c):
        for i in range(r):
            for j in range(c):
                if i != 0 and j != 0 and i != r - 1 and j != c - 1:   # not a border element
                    l[i][j] = 0


    m = int(input())
    n = int(input())
    l = create_matrix(m, n)
    replace_by_zero(l, m, n)
    for i in range(m):
        for j in range(n):
            if j != n - 1:
                print(l[i][j], end=' ')
            else:
                print(l[i][j])


# =========================================================================
# QUESTION 5: Collatz steps
# =========================================================================
def collatz_repeat(n):
    count = 0
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        count += 1
    return count

# Recursive version:
# def collatz_repeat(n):
#     if n == 1:
#         return 0
#     if n % 2 == 0:
#         return 1 + collatz_repeat(n // 2)
#     return 1 + collatz_repeat(3 * n + 1)


# hidden driver code from the portal: reads input, calls the function, prints
GRPA_Q5_DRIVER = '''
n = int(input())
print(collatz_repeat(n))
'''


def grpa_q5():
    """
    Q5. The `Collatz` function is defined for a positive integer $n$ as follows:
    - $f(n) = 3n + 1$ if $n$ is odd
    - $f(n) = n / 2$ if $n$ is even

    We consider the repeated application of the Collatz function starting with a given integer $n$:
    $f(n), f(f(n)), f(f(f(n))), \\dots$ It is conjectured that no matter which positive integer $n$ you start
    from, the sequence will always reach 1.

    For example, if $n = 10$ the sequence is: 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1. Thus, starting from $n = 10$,
    you need to apply the function $f$ six times in order to first reach 1.

    Write a function `collatz_repeat(n)`, where `1 < n <= 32000`, that returns the number of times $f$ has to be
    applied repeatedly in order to first reach 1. (Try both a loop and a recursive version!)

    Note: you don't need to read input or print the output. The hidden driver code (shown in the
    notebook check cell) reads the input, calls your function and prints the result.

    Example 1
    Input:
        101
    Output:
        25

    Example 2
    Input:
        100
    Output:
        25

    Example 3
    Input:
        2463
    Output:
        208

    Example 4
    Input:
        7
    Output:
        16
    """
    exec(GRPA_Q5_DRIVER, globals())


# =========================================================================
# SELF CHECK
# =========================================================================

if __name__ == "__main__":
    check('GRPA Question 1', grpa_q1, [
        ('123', """one
two
three
oneTwoThree"""),
        ('5440', """five
four
four
zero
fiveFourFourZero"""),
        ('10101', """one
zero
one
zero
one
oneZeroOneZeroOne"""),
        ('123456789', """one
two
three
four
five
six
seven
eight
nine
oneTwoThreeFourFiveSixSevenEightNine"""),
        ('66666', """six
six
six
six
six
sixSixSixSixSix"""),
    ])
    check('GRPA Question 2', grpa_q2, [
        ("""TEST CASE 1
2
id,sub1,sub2,sub3
1,85,65,90
2,100,56,34""", 'CORRECT'),
        ("""TEST CASE 2
5
id,maths,physics,chemistry,biology,compsci
1,10,20,30,40,50
2,60,70,80,90,100
3,100,98,38,49,29
4,100,100,100,100,100
5,78,39,98,29,98""", 'CORRECT'),
        ("""TEST CASE 3
1
id,s1,s2
1,78,45""", 'CORRECT'),
        ("""TEST CASE 4
10
id,Maths
1,10
2,20
3,30
4,40
5,50
6,60
7,70
8,80
9,90
10,100""", 'CORRECT'),
    ])
    check('GRPA Question 3', grpa_q3, [
        ('TEST CASE 1', 'CORRECT'),
        ('TEST CASE 2', 'CORRECT'),
        ('TEST CASE 3', 'CORRECT'),
        ('TEST CASE 4', 'CORRECT'),
        ('TEST CASE 5', 'CORRECT'),
        ('TEST CASE 6', 'CORRECT'),
    ])
    check('GRPA Question 4', grpa_q4, [
        ("""4
4
1 2 3 4
2 3 4 5
3 4 5 6
4 5 6 7""", """1 2 3 4
2 0 0 5
3 0 0 6
4 5 6 7"""),
        ("""4
3
2 3 4
2 3 4
4 6 7
8 7 5""", """2 3 4
2 0 4
4 0 7
8 7 5"""),
        ("""5
5
1 2 3 4 5
-1 -2 -3 -4 -5
7 8 9 4 5
2 1 3 4 5
1 4 7 8 9""", """1 2 3 4 5
-1 0 0 0 -5
7 0 0 0 5
2 0 0 0 5
1 4 7 8 9"""),
        ("""6
4
0 0 0 0
0 1 2 0
0 2 5 0
0 1 5 0
0 2 5 0
0 0 0 0""", """0 0 0 0
0 0 0 0
0 0 0 0
0 0 0 0
0 0 0 0
0 0 0 0"""),
        ("""4
4
1 2 3 4
3 0 0 5
4 0 0 6
2 3 4 5""", """1 2 3 4
3 0 0 5
4 0 0 6
2 3 4 5"""),
    ])
    check('GRPA Question 5', grpa_q5, [
        ('101', '25'),
        ('100', '25'),
        ('2463', '208'),
        ('7', '16'),
        ('30000', '178'),
        ('31999', '98'),
        ('125', '108'),
        ('999', '49'),
    ])
    print("All Week 7 GRPA checks passed!")
