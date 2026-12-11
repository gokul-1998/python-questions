"""
WEEK 8 - PRACTICE PROGRAMMING ASSIGNMENT (PPA)
Topics: string methods (count, strip, split), tuples and sorting, dictionaries, nested lists, recursion, ast.literal_eval

Each function = one question. The docstring is the question, the body is the
reference solution (the same code you would submit on the portal, wrapped in a
function). Run this file to self-check every solution against all test cases.
Practice notebook: week8_practice.ipynb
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
# QUESTION 1: Distance travelled on a grid
# =========================================================================
def ppa_q1():
    """
    Q1. Consider a grid of 11 x 11 nodes numbered from 0 to 10 in each direction.
    - The distance between one node and the next connected node is 1 unit.
    - One can go in any direction; each letter counts as 1 unit in the respective direction:
      `N` North, `S` South, `E` East, `W` West.

    For example, the path `NNNNEEENE` starting from (0, 0) goes 4 units north, 3 east, 1 north and 1 east.

    Write a Python program to take a path string as input from the user and print the total distance travelled.

    Example 1
    Input:
        NNNNEEENE
    Output:
        9

    Example 2
    Input:
        NEWS
    Output:
        4
    """
    p = input()
    # every letter is one step of 1 unit
    print(p.count('N') + p.count('E') + p.count('S') + p.count('W'))


# =========================================================================
# QUESTION 2: Is it a block?
# =========================================================================
def isBlock(l):
    l = sorted(l)   # bottom-left, top-left, bottom-right, top-right
    b = 0
    if (l[0][0], l[0][1] + 1) == l[1]:        # bottom-left and top-left
        b += 1
    if (l[0][0] + 1, l[0][1]) == l[2]:        # bottom-left and bottom-right
        b += 1
    if (l[0][0] + 1, l[0][1] + 1) == l[3]:    # bottom-left and top-right
        b += 1
    return b == 3


# hidden driver code from the portal: reads input, calls the function, prints
PPA_Q2_DRIVER = '''
import ast

def parse(inp):
    return ast.literal_eval(inp)

fncall = input()
lparen = fncall.find("(")
rparen = fncall.rfind(")")
fname = fncall[:lparen]
farg = fncall[lparen + 1:rparen]

if fname == "isBlock":
    print(isBlock(parse(farg)))
else:
    print("Function", fname, "unknown")
'''


def ppa_q2():
    """
    Q2. Consider a grid of 11 x 11 nodes numbered from 0 to 10 in each direction. A **block** is a closed loop of
    four distinct adjacent connected nodes (a unit square).
    - `(0, 0), (1, 0), (1, 1)` and `(0, 1)` form a block.
    - `(0, 0), (1, 0), (1, 1)` and `(1, 2)` do not form a block.

    Write a function `isBlock` that takes a list of four nodes (as tuples) and returns `True` if they form a
    block and `False` otherwise.

    Input format (read by the driver code): the function call itself, e.g. `isBlock([(0, 0), (1, 0), (1, 1), (0, 1)])`.

    Note: you don't need to read input or print the output. The hidden driver code (shown in the
    notebook check cell) reads the input, calls your function and prints the result.

    Example 1
    Input:
        isBlock([(0, 0), (1, 0), (1, 1), (0, 1)])
    Output:
        True

    Example 2
    Input:
        isBlock([(0, 0), (1, 0), (1, 1), (1, 4)])
    Output:
        False
    """
    exec(PPA_Q2_DRIVER, globals())


# =========================================================================
# QUESTION 3: Ticket reservation system
# =========================================================================
def ppa_q3_answer():
    global log
    available_tickets = 100
    log = {}
    for k in ['S', 'C', 'W', 'O']:
        log[k] = 0
    line = input().strip()
    while line:
        t = line[:5]                               # time HH:MM
        if '10:00' <= t <= '17:00':                # within booking hours
            tk = line[5:].strip().split()          # ticket types and numbers
            d = {}
            for i in range(0, len(tk), 2):
                d[tk[i]] = int(tk[i + 1])
            total = 0
            for k in d:
                total += d[k]
            if total <= available_tickets:         # enough tickets left
                available_tickets -= total
                for k in d:
                    log[k] += d[k]
        line = input().strip()


# hidden driver code from the portal: reads input, calls the function, prints
PPA_Q3_DRIVER = '''
ppa_q3_answer()
sold = 0
for i in log:
    sold += log[i]
print(f'Tickets sold: {sold}')
print(f'Tickets remaining: {100 - sold}')
print(f'Senior citizens: {log["S"]}')
print(f'Children: {log["C"]}')
print(f'Women: {log["W"]}')
print(f'Other: {log["O"]}')
'''


def ppa_q3():
    """
    Q3. Write a Python program for a ticket reservation system. The operational details are:
    - 100 tickets are available.
    - Booking time starts at 10:00 and closes at 17:00 (both inclusive). Any booking that falls outside the booking
      time is rejected.
    - One person can book tickets for multiple persons, so a reservation is either completely reserved or completely
      rejected (if there are not enough tickets left).
    - Assume that multiple bookings do not happen at the same time.
    - `HH:MM S 10 C 25 W 20 O 5` is an example line of input:
      - `S`, `C`, `W` and `O` denote Senior citizen, Child, Woman and Others respectively.
      - The line always starts with `HH:MM`, the time in 24-hour format.
      - `S 10` means 10 tickets for Senior citizens, and similarly for the other identifiers.
      - Ticket types can come in any order; the count always follows its identifier.
        The example above is equivalent to `HH:MM C 25 S 10 O 5 W 20`.
    - The last line of input is an empty line.

    Update the dictionary `log` (keys `'S'`, `'C'`, `'W'`, `'O'` -> number of tickets sold of that type). You don't need
    to print anything: the visible suffix code on the portal prints the summary from `log`. Keep the line
    `global log` so that `log` is visible outside the function.

    Example 1
    Input:
        09:15 S 1 C 1 O 1
        10:00 S 12 O 21
        12:00 W 19
        13:01 O 12
        14:15 O 15 W 12 C 1

    Output:
        Tickets sold: 92
        Tickets remaining: 8
        Senior citizens: 12
        Children: 1
        Women: 31
        Other: 48

    Example 2
    Input:
        09:15 S 1 C 1 O 1
        10:00 S 12 O 21
        12:00 W 19
        13:01 O 12
        14:15 O 15 W 12 C 1
        14:16 O 25
        16:17 O 5

    Output:
        Tickets sold: 97
        Tickets remaining: 3
        Senior citizens: 12
        Children: 1
        Women: 31
        Other: 53
    """
    exec(PPA_Q3_DRIVER, globals())


# =========================================================================
# QUESTION 4: Find * in a nested list
# =========================================================================
def findMe(l):
    found = False
    for i in l:
        if i == '*':
            return True
        if type(i) == list:              # search inside the inner list too
            found = found or findMe(i)
    return found


# hidden driver code from the portal: reads input, calls the function, prints
PPA_Q4_DRIVER = '''
import ast

def parse(inp):
    return ast.literal_eval(inp)

fncall = input()
lparen = fncall.find("(")
rparen = fncall.rfind(")")
fname = fncall[:lparen]
farg = fncall[lparen + 1:rparen]

if fname == "findMe":
    print(findMe(parse(farg)))
else:
    print("Function", fname, "unknown")
'''


def ppa_q4():
    """
    Q4. Write a function `findMe` that returns `True` if a `'*'` is present anywhere in the nested list (at any depth)
    and `False` otherwise.

    Hint: use recursion - if an element is itself a list, search inside it.

    Input format (read by the driver code): the function call itself, e.g. `findMe([['a'], ['*']])`.

    Note: you don't need to read input or print the output. The hidden driver code (shown in the
    notebook check cell) reads the input, calls your function and prints the result.

    Note: Two private inputs in the PDF are not valid Python (`findMe([*])` and `findMe([[1,2,3,],,[[[[[]]]]],[1,2]])`); they are corrected here to `findMe(['*'])` and `findMe([[1,2,3,],[[[[[]]]]],[1,2]])`.

    Example 1
    Input:
        findMe([['a', 'z'], ['b'], ['c'], [['d'], [[5], ['*'], []], [], ['j']]])
    Output:
        True

    Example 2
    Input:
        findMe([['a', 'z'], ['b'], ['c'], [['d'], [[5], [], []], [], ['j']]])
    Output:
        False

    Example 3
    Input:
        findMe([['a', 'z'], ['b'], ['c'], [['d'], [[5], [], []], [], ['j']], '*'])
    Output:
        True
    """
    exec(PPA_Q4_DRIVER, globals())


# =========================================================================
# QUESTION 5: Nested list <-> dictionary
# =========================================================================
def listToDict(l):
    d = {}
    for i in range(len(l)):              # rows
        d[i] = {}
        for j in range(len(l[i])):       # columns of row i
            d[i][j] = l[i][j]
    return d


def dictToList(d):
    rows = max(d.keys()) + 1             # outer list length
    cols = 0                             # inner list length
    for i in d:
        for j in d[i]:
            if j + 1 > cols:
                cols = j + 1
    l = []
    for i in range(rows):
        l.append([])
        for j in range(cols):
            if i in d and j in d[i]:
                l[-1].append(d[i][j])
            else:
                l[-1].append(0)          # 0 where there is no key
    return l


# hidden driver code from the portal: reads input, calls the function, prints
PPA_Q5_DRIVER = '''
import ast

def parse(inp):
    return ast.literal_eval(inp)

fncall = input()
lparen = fncall.find("(")
rparen = fncall.rfind(")")
fname = fncall[:lparen]
farg = fncall[lparen + 1:rparen]

if fname == "listToDict":
    print(listToDict(parse(farg)))
elif fname == "dictToList":
    print(dictToList(parse(farg)))
else:
    print("Function", fname, "unknown")
'''


def ppa_q5():
    """
    Q5. Write a function `listToDict` to convert a nested list (two levels) into a dictionary whose keys are the
    indices of the nested list.
    - Let `l` be the passed nested list and `d` the returned dictionary; `l[i][j] == d[i][j]` should be `True`
      for all valid indices / keys `i` and `j`.

    Write a function `dictToList` to convert a dictionary (two levels) into a nested list whose indices are the
    keys of the dictionary.
    - Let `d` be the passed dictionary and `l` the returned nested list; `d[i][j] == l[i][j]` should be `True`
      for all valid keys `i` and `j`.
    - The keys of the dictionaries are always integers from 0 to 100.
    - `0` is placed in the positions where there is no key.
    - The size of the list should be just enough to accommodate all the keys in the dictionary as list indices
      (every inner list has the same length).

    Input format (read by the driver code): the function call itself, e.g. `listToDict([[1], [1,2]])`.

    Note: you don't need to read input or print the output. The hidden driver code (shown in the
    notebook check cell) reads the input, calls your function and prints the result.

    Example 1
    Input:
        listToDict([[1],[1,2]])
    Output:
        {0: {0: 1}, 1: {0: 1, 1: 2}}

    Example 2
    Input:
        dictToList({1:{5:1, 2:9}, 3:{0:1}})
    Output:
        [[0, 0, 0, 0, 0, 0], [0, 0, 9, 0, 0, 1], [0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0]]
    """
    exec(PPA_Q5_DRIVER, globals())


# =========================================================================
# SELF CHECK
# =========================================================================

if __name__ == "__main__":
    check('PPA Question 1', ppa_q1, [
        ('NNNNEEENE', '9'),
        ('NEWS', '4'),
        ('NEEWWWSSEWEWEWS', '15'),
        ('EEEEEEEEEEEEE', '13'),
        ('N', '1'),
    ])
    check('PPA Question 2', ppa_q2, [
        ('isBlock([(0, 0), (1, 0), (1, 1), (0, 1)])', 'True'),
        ('isBlock([(0, 0), (1, 0), (1, 1), (1, 4)])', 'False'),
        ('isBlock([(0, 0), (1, 0), (1, 1), (1, 0)])', 'False'),
        ('isBlock([(2, 1), (3, 1), (3, 2), (2, 2)])', 'True'),
        ('isBlock([(5, 5), (6, 6), (5, 6), (6, 5)])', 'True'),
        ('isBlock([(1, 1), (1, 1), (1, 1), (1, 1)])', 'False'),
    ])
    check('PPA Question 3', ppa_q3, [
        ("""09:15 S 1 C 1 O 1
10:00 S 12 O 21
12:00 W 19
13:01 O 12
14:15 O 15 W 12 C 1
""", """Tickets sold: 92
Tickets remaining: 8
Senior citizens: 12
Children: 1
Women: 31
Other: 48"""),
        ("""09:15 S 1 C 1 O 1
10:00 S 12 O 21
12:00 W 19
13:01 O 12
14:15 O 15 W 12 C 1
14:16 O 25
16:17 O 5
""", """Tickets sold: 97
Tickets remaining: 3
Senior citizens: 12
Children: 1
Women: 31
Other: 53"""),
        ("""12:00 W 19
13:01 O 12
14:15 O 15 W 12 C 1
14:16 O 25
16:17 O 5
""", """Tickets sold: 89
Tickets remaining: 11
Senior citizens: 0
Children: 1
Women: 31
Other: 57"""),
        ("""09:15 S 1 C 1 O 1
10:00 S 12 O 21
12:00 W 19
13:01 O 12
14:15 O 15 W 12 C 1
14:16 O 25
16:17 O 5
17:00 W 3
""", """Tickets sold: 100
Tickets remaining: 0
Senior citizens: 12
Children: 1
Women: 34
Other: 53"""),
        ("""09:15 S 1 C 1 O 1
10:00 S 12 O 21
12:00 W 19
13:01 O 12
14:15 O 15 W 12 C 1
14:16 O 25
16:17 O 5
17:00 W 2
17:01 O 1
""", """Tickets sold: 99
Tickets remaining: 1
Senior citizens: 12
Children: 1
Women: 33
Other: 53"""),
    ])
    check('PPA Question 4', ppa_q4, [
        ("findMe([['a', 'z'], ['b'], ['c'], [['d'], [[5], ['*'], []], [], ['j']]])", 'True'),
        ("findMe([['a', 'z'], ['b'], ['c'], [['d'], [[5], [], []], [], ['j']]])", 'False'),
        ("findMe([['a', 'z'], ['b'], ['c'], [['d'], [[5], [], []], [], ['j']], '*'])", 'True'),
        ("findMe([[1,2,3,],[1,2,'*']])", 'True'),
        ("findMe(['*'])", 'True'),
        ('findMe([[],[],[],[[],[],[],[],[],[],[[[[[[[]]]]]]]]])', 'False'),
        ("findMe([[],[],[],[[],[],[],[],[],[],[[[[[[['*']]]]]]]]])", 'True'),
        ('findMe([[1,2,3,],[1,2]])', 'False'),
        ('findMe([[1,2,3,],[[[[[]]]]],[1,2]])', 'False'),
    ])
    check('PPA Question 5', ppa_q5, [
        ('listToDict([[1],[1,2]])', '{0: {0: 1}, 1: {0: 1, 1: 2}}'),
        ('dictToList({1:{5:1, 2:9}, 3:{0:1}})', '[[0, 0, 0, 0, 0, 0], [0, 0, 9, 0, 0, 1], [0, 0, 0, 0, 0, 0], [1, 0, 0, 0, 0, 0]]'),
        ('listToDict([[1,2,2,2,2,2,2],[1,2,2]])', '{0: {0: 1, 1: 2, 2: 2, 3: 2, 4: 2, 5: 2, 6: 2}, 1: {0: 1, 1: 2, 2: 2}}'),
        ('listToDict([[1,2,3]])', '{0: {0: 1, 1: 2, 2: 3}}'),
        ('listToDict([[1,2],[3,4]])', '{0: {0: 1, 1: 2}, 1: {0: 3, 1: 4}}'),
        ('dictToList({10:{1:0},1:{3:12}})', '[[0, 0, 0, 0], [0, 0, 0, 12], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]'),
        ('dictToList({10:{0:0}})', '[[0], [0], [0], [0], [0], [0], [0], [0], [0], [0], [0]]'),
        ('dictToList({0:{0:0}})', '[[0]]'),
    ])
    print("All Week 8 PPA checks passed!")
