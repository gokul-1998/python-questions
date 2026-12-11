"""
WEEK 6 - PRACTICE PROGRAMMING ASSIGNMENT (PPA)
Topics: lists and slicing, dictionaries (items, keys, del), nested dictionaries, sets and set operations, writing sorting / min / max logic by hand

Each function = one question. The docstring is the question, the body is the
reference solution (the same code you would submit on the portal, wrapped in a
function). Run this file to self-check every solution against all test cases.
Practice notebook: week6_practice.ipynb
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
# QUESTION 1: Shift a person in the queue
# =========================================================================
def shift_a_person(order_list, position=1):
    # position set to 1 if it is out of bound [1, len(order_list)]
    if position not in range(1, len(order_list) + 1):
        position = 1
    # new list by slicing; the element at position goes to the end
    new_order_list = order_list[:position - 1] + order_list[position:] + order_list[position - 1:position]
    # remove an element (from the beginning) while it occurs multiple times
    for num in new_order_list[:]:          # new_order_list[:] is a copy
        if new_order_list.count(num) > 1:
            new_order_list.remove(num)
    return new_order_list


# hidden driver code from the portal: reads input, calls the function, prints
PPA_Q1_DRIVER = '''
order_list = list(map(int, input().split(" ")))
position = int(input())
print(shift_a_person(order_list, position))
'''


def ppa_q1():
    """
    Q1. Suppose a crowd is waiting outside a shop counter forming a waiting line for collecting valuables.
    Each person holds a piece of paper with an order number written on it. One of the persons at a
    given position leaves the queue for some reason and joins at the end of the queue.
    Write a Python function `shift_a_person` to imitate this scenario.

    1. The function has two parameters:
       - a list named `order_list` of positive integers representing the order number of each person in the queue, and
       - a variable `position` of type `int` indicating the initial position of the person to be shifted to the end
         of the list. The position is counted from left to right starting from 1.
    2. The person located at `position` is moved to the end of the list. This means the corresponding order number
       becomes the rightmost element of the updated list. If the position is invalid (less than 1 or more than the
       length of the list), it should be considered as the first person in the list from the left.
    3. If two or more persons have the same order number, a person holding a duplicate order number is removed
       from the beginning of the list until every person is left with a unique order number.
    4. Point 2 is followed by point 3 (executed in this order). The updated list is returned by the function.

    Input format (read by the driver code): the first line is the space-separated order numbers, the second line is `position`.

    Note: you don't need to read input or print the output. The hidden driver code (shown in the
    notebook check cell) reads the input, calls your function(s) and prints the result.

    Example 1
    Input:
        1 2 3 4 5 6 7 8 9
        6
    Output:
        [1, 2, 3, 4, 5, 7, 8, 9, 6]

    Example 2
    Input:
        1 2 3 4 5 6 7 2 9
        6
    Output:
        [1, 3, 4, 5, 7, 2, 9, 6]
    """
    exec(PPA_Q1_DRIVER, globals())


# =========================================================================
# QUESTION 2: Table form to record form
# =========================================================================
def table_to_record(table_db):
    # list of empty dictionaries, one per record
    record_db = []
    for i in range(len(table_db[0][list(table_db[0].keys())[0]])):
        record_db.append(dict())
    # add values from each column of table_db to the record dictionaries
    for data in table_db:
        for key, value_list in data.items():
            idx = 0
            for ele in value_list:
                record_db[idx][key] = ele
                idx += 1
    return record_db


# hidden driver code from the portal: reads input, calls the function, prints
PPA_Q2_DRIVER = '''
table_db = {
    1: [{'Roll': [1, 2, 3]}, {'Name': ['A', 'B', 'C']}, {'Course': ['X', 'Y', 'Z']}],
    2: [{"A": [1, 2, 3]}, {"B": ["1", "2", "3"]}, {"C": [1, 2.0, "abc"]}],
    3: [{1: [1, 2, 3]}, {2: ["A", "B", "C"]}, {3: ["X", "Y", "Z"]}],
    4: [{"roll": [100, 200, 300]}, {"name": ["Joy", "Anand", "Sunita"]}, {"city": ["Delhi", "Kochi", "Pune"]}]
}

print(table_to_record(table_db[int(input())]))
'''


def ppa_q2():
    """
    Q2. You are given data in **tabular form** (column measure): a list of dictionaries where each dictionary has
    one key (the column name) whose value is the list of values in that column.

    ```text
    Input form (tabular form)                Output form (record form)
    [                                        [
     {col_A: [A_val_1, A_val_2, ...]},        {col_A: A_val_1, col_B: B_val_1, col_C: C_val_1, ...},
     {col_B: [B_val_1, B_val_2, ...]},        {col_A: A_val_2, col_B: B_val_2, col_C: C_val_2, ...},
     ...                                      ...
    ]                                        ]
    ```

    Example:

    ```text
    [{'Roll': [1, 2, 3]}, {'Name': ['A', 'B', 'C']}, {'Course': ['X', 'Y', 'Z']}]
    ->
    [{'Roll': 1, 'Name': 'A', 'Course': 'X'}, {'Roll': 2, 'Name': 'B', 'Course': 'Y'}, {'Roll': 3, 'Name': 'C', 'Course': 'Z'}]
    ```

    You are asked to convert this data into **record form** (row measure): also a list of dictionaries, where each
    dictionary is made of one value from every column.

    Write a generic Python function `table_to_record` that takes data in the tabular form and returns the data in
    record form. The driver code picks the input data based on the test case number (the input).

    Note: you don't need to read input or print the output. The hidden driver code (shown in the
    notebook check cell) reads the input, calls your function(s) and prints the result.

    Example 1
    Input:
        1
    Output:
        [{'Roll': 1, 'Name': 'A', 'Course': 'X'}, {'Roll': 2, 'Name': 'B', 'Course': 'Y'}, {'Roll': 3, 'Name': 'C', 'Course': 'Z'}]
    """
    exec(PPA_Q2_DRIVER, globals())


# =========================================================================
# QUESTION 3: Entity database (dictionary of dictionaries)
# =========================================================================
def add_record(data_table, entity_dict):
    data_table[entity_dict["uid"]] = entity_dict
    return data_table


def search_record(data_table, entity_id):
    if entity_id in data_table.keys():
        return data_table[entity_id]
    else:
        return None


def update_record(data_table, entity_id, key, value):
    if entity_id in data_table.keys():
        data_table[entity_id][key] = value
    return data_table


def delete_record(data_table, entity_id):
    if entity_id in data_table:
        del data_table[entity_id]
    return data_table


# hidden driver code from the portal: reads input, calls the function, prints
PPA_Q3_DRIVER = '''
import json
entity_dict = json.loads(input())     # convert the input JSON string to a dictionary
entity_id = int(input())

data_table = {}
data_table = add_record(data_table, entity_dict)
print(data_table)
print(search_record(data_table, entity_id))
data_table = update_record(data_table, entity_id, list(data_table[entity_id].keys())[1], "X")
print(data_table)
data_table = delete_record(data_table, entity_id)
print(data_table)
'''


def ppa_q3():
    """
    Q3. Write a program to accept entity details from the user and store them in a dictionary-of-dictionaries
    database called `data_table`.

    A sample entity record can be represented as: `entity_dict = {"uid": entity_id, "a": a_value, "b": b_value, ...}`.
    The key `"uid"` of `entity_dict` is mandatory (and always the first key) and its value `entity_id` is always a
    unique positive integer. This value is used as the key in `data_table` to store the record `entity_dict`.
    In an entity record, all keys are strings, while values other than `entity_id` can be strings or numbers.

    | Function | Use |
    |---|---|
    | `add_record(data_table, entity_dict)` | Adds `entity_dict` to `data_table` and returns the modified `data_table`. |
    | `search_record(data_table, entity_id)` | Returns the entity record (like `entity_dict`) if the uid is found, otherwise returns `None`. |
    | `update_record(data_table, entity_id, key, value)` | Updates the value of `key` in the entity record if found and returns the updated `data_table`. If no record is found, nothing is updated; return `data_table` as it is. |
    | `delete_record(data_table, entity_id)` | Deletes the entity record and returns the modified `data_table`. If the record is not found, nothing is deleted; return `data_table` as it is. |

    `data_table` is empty at the beginning and these functions are called in the order listed.

    Input format (read by the driver code): line 1 is the entity record as a JSON string, line 2 is `entity_id`.

    Note: you don't need to read input or print the output. The hidden driver code (shown in the
    notebook check cell) reads the input, calls your function(s) and prints the result.

    Example 1
    Input:
        {"uid": 101, "emp_name": "Hari", "emp_sal": 100000}
        101
    Output:
        {101: {'uid': 101, 'emp_name': 'Hari', 'emp_sal': 100000}}
        {'uid': 101, 'emp_name': 'Hari', 'emp_sal': 100000}
        {101: {'uid': 101, 'emp_name': 'X', 'emp_sal': 100000}}
        {}
    """
    exec(PPA_Q3_DRIVER, globals())


# =========================================================================
# QUESTION 4: Dictionary helper functions
# =========================================================================
def min_dict_key(data):
    min_key = list(data.keys())[0]
    for key in data:
        if min_key > key:
            min_key = key
    return min_key


def max_dict_key(data):
    max_key = list(data.keys())[0]
    for key in data:
        if max_key < key:
            max_key = key
    return max_key


def min_value_dict_key(data):
    min_value_key, min_value = list(data.items())[0]
    for key, value in data.items():
        if min_value > value:          # strict: keeps the first item on ties
            min_value, min_value_key = value, key
    return min_value_key


def max_value_dict_key(data):
    max_value_key, max_value = list(data.items())[0]
    for key, value in data.items():
        if max_value < value:
            max_value, max_value_key = value, key
    return max_value_key


def sort_by_key(data, order="asc"):
    data = dict(data)              # work on a copy
    sorted_list = []
    for _ in range(len(data)):
        # repeatedly remove the item with the min (or max) key
        key = max_dict_key(data) if order == "desc" else min_dict_key(data)
        sorted_list.append((key, data[key]))
        del data[key]
    return sorted_list


def sort_by_value(data, order="asc"):
    data = dict(data)
    sorted_list = []
    for _ in range(len(data)):
        # repeatedly remove the item with the min (or max) value
        key = max_value_dict_key(data) if order == "desc" else min_value_dict_key(data)
        sorted_list.append((key, data[key]))
        del data[key]
    return sorted_list


# hidden driver code from the portal: reads input, calls the function, prints
PPA_Q4_DRIVER = '''
table = {
    1: {1: 40, 2: 39, 3: 20, 4: 33, 5: 36},
    2: {4: 40, 5: 39, 3: 20, 6: 33, 2: 36},
    3: {1: 40, 2: 20, 3: 20, 4: 36, 5: 36},
    4: {5: 40, 4: 20, 3: 20, 2: 36, 1: 36},
    5: {5: 5, 4: 4, 3: 3, 2: 2, 1: 1},
    6: {1: 5, 2: 4, 3: 3, 4: 2, 5: 1}
}
data = table[int(input())]

print(min_dict_key(data))
print(max_dict_key(data))
print(min_value_dict_key(data))
print(max_value_dict_key(data))
print(sort_by_key(data, "asc"))
print(sort_by_key(data, "desc"))
print(sort_by_value(data, "asc"))
print(sort_by_value(data, "desc"))
'''


def ppa_q4():
    """
    Q4. Write the function bodies for these dictionary functions (without using `min()`, `max()`, `sorted()` or `.sort()` -
    practise writing the logic yourself):

    | Function | Use |
    |---|---|
    | `min_dict_key(data)` | Returns the minimum key in the dictionary `data` |
    | `max_dict_key(data)` | Returns the maximum key in the dictionary `data` |
    | `min_value_dict_key(data)` | Returns the key corresponding to the minimum value in `data`. If two items have equal values, the key of the first item is returned. |
    | `max_value_dict_key(data)` | Returns the key corresponding to the maximum value in `data`. If two items have equal values, the key of the first item is returned. |
    | `sort_by_key(data, order="asc")` | Returns a list of tuples `[(key, value), ...]`, one per item of `data`, sorted by key. `order` is `"asc"` (default) or `"desc"`. |
    | `sort_by_value(data, order="asc")` | Returns a list of tuples `[(key, value), ...]` sorted by value. `order` is `"asc"` (default) or `"desc"`. If two items have equal values, the item that comes first in `data` is taken first. |

    The driver picks a dictionary based on the test case number (the input) and prints the result of every function call.

    | Input | data |
    |---|---|
    | 1 | `{1:40, 2:39, 3:20, 4:33, 5:36}` |
    | 2 | `{4:40, 5:39, 3:20, 6:33, 2:36}` |
    | 3 | `{1:40, 2:20, 3:20, 4:36, 5:36}` |
    | 4 | `{5:40, 4:20, 3:20, 2:36, 1:36}` |
    | 5 | `{5:5, 4:4, 3:3, 2:2, 1:1}` |
    | 6 | `{1:5, 2:4, 3:3, 4:2, 5:1}` |

    Note: you don't need to read input or print the output. The hidden driver code (shown in the
    notebook check cell) reads the input, calls your function(s) and prints the result.

    Example 1
    Input:
        1
    Output:
        1
        5
        3
        1
        [(1, 40), (2, 39), (3, 20), (4, 33), (5, 36)]
        [(5, 36), (4, 33), (3, 20), (2, 39), (1, 40)]
        [(3, 20), (4, 33), (5, 36), (2, 39), (1, 40)]
        [(1, 40), (2, 39), (5, 36), (4, 33), (3, 20)]

    Example 2
    Input:
        2
    Output:
        2
        6
        3
        4
        [(2, 36), (3, 20), (4, 40), (5, 39), (6, 33)]
        [(6, 33), (5, 39), (4, 40), (3, 20), (2, 36)]
        [(3, 20), (6, 33), (2, 36), (5, 39), (4, 40)]
        [(4, 40), (5, 39), (2, 36), (6, 33), (3, 20)]
    """
    exec(PPA_Q4_DRIVER, globals())


# =========================================================================
# QUESTION 5: Students and sports (sets)
# =========================================================================
def ppa_q5():
    """
    Q5. Among a group of students, some play sport `a`, some play `b`, and some play `c`.

    | Id | Description | Set |
    |---|---|---|
    | 1 | played a | `a` |
    | 2 | played b | `b` |
    | 3 | played c | `c` |
    | 4 | played both a and b | `a_and_b` |
    | 5 | played both b and c | `b_and_c` |
    | 6 | played both a and c | `a_and_c` |
    | 7 | played a and b and c | `a_and_b_and_c` |
    | 8 | played any of the three sports (set of all students) | `a_or_b_or_c` |
    | 9 | played only a and b, not c | `only_a_and_b_not_c` |
    | 10 | played only a and c, not b | `only_a_and_c_not_b` |
    | 11 | played only b and c, not a | `only_b_and_c_not_a` |
    | 12 | played only a | `only_a` |
    | 13 | played only b | `only_b` |
    | 14 | played only c | `only_c` |

    The probability of an event `e` on a sample space `s` is $P(e) = n(e) / n(s)$, where $n(e)$ is the number of
    elements in the set `e`. Here the sample space `s` is the set `a_or_b_or_c` (all students in the group).

    Write a program that reads three lines (the students of `a`, `b` and `c`, values separated by commas) and prints,
    for each of the 14 sets in the order listed, the element count and the probability separated by a comma.
    Round the probability to 1 decimal place (e.g. `f"{p:.1f}"`).

    Note: elements in each set represent unique students; a student can be a number or a string. Duplicates in a line count once.
    You may use Python's set operators or write your own set functions.

    Example 1
    Input:
        1,4,7,10
        1,3,5,7,9,10
        1,2,4,6,8,10
    Output:
        4,0.4
        6,0.6
        6,0.6
        3,0.3
        2,0.2
        3,0.3
        2,0.2
        10,1.0
        1,0.1
        1,0.1
        0,0.0
        0,0.0
        3,0.3
        3,0.3
    """
    a = set(input().split(","))
    b = set(input().split(","))
    c = set(input().split(","))

    a_and_b = a & b
    b_and_c = b & c
    a_and_c = a & c
    a_and_b_and_c = a & b & c
    a_or_b_or_c = a | b | c
    only_a_and_b_not_c = (a & b) - c
    only_a_and_c_not_b = (a & c) - b
    only_b_and_c_not_a = (b & c) - a
    only_a = (a - b) - c
    only_b = (b - a) - c
    only_c = (c - a) - b

    sets_in_order = [a, b, c, a_and_b, b_and_c, a_and_c, a_and_b_and_c, a_or_b_or_c,
                     only_a_and_b_not_c, only_a_and_c_not_b, only_b_and_c_not_a,
                     only_a, only_b, only_c]
    for s in sets_in_order:
        print(f"{len(s)},{len(s) / len(a_or_b_or_c):.1f}")


# =========================================================================
# SELF CHECK
# =========================================================================

if __name__ == "__main__":
    check('PPA Question 1', ppa_q1, [
        ("""1 2 3 4 5 6 7 8 9
6""", '[1, 2, 3, 4, 5, 7, 8, 9, 6]'),
        ("""1 2 3 4 5 6 7 2 9
6""", '[1, 3, 4, 5, 7, 2, 9, 6]'),
        ("""1 3 4 5 6 7 7 8
3""", '[1, 3, 5, 6, 7, 8, 4]'),
        ("""27 73 13 98 56 37
9""", '[73, 13, 98, 56, 37, 27]'),
        ("""27 73 13 98 56 37 13 13
2""", '[27, 98, 56, 37, 13, 73]'),
        ("""27 27 27 27
2""", '[27]'),
    ])
    check('PPA Question 2', ppa_q2, [
        ('1', "[{'Roll': 1, 'Name': 'A', 'Course': 'X'}, {'Roll': 2, 'Name': 'B', 'Course': 'Y'}, {'Roll': 3, 'Name': 'C', 'Course': 'Z'}]"),
        ('2', "[{'A': 1, 'B': '1', 'C': 1}, {'A': 2, 'B': '2', 'C': 2.0}, {'A': 3, 'B': '3', 'C': 'abc'}]"),
        ('3', "[{1: 1, 2: 'A', 3: 'X'}, {1: 2, 2: 'B', 3: 'Y'}, {1: 3, 2: 'C', 3: 'Z'}]"),
        ('4', "[{'roll': 100, 'name': 'Joy', 'city': 'Delhi'}, {'roll': 200, 'name': 'Anand', 'city': 'Kochi'}, {'roll': 300, 'name': 'Sunita', 'city': 'Pune'}]"),
    ])
    check('PPA Question 3', ppa_q3, [
        ('{"uid": 101, "emp_name": "Hari", "emp_sal": 100000}\n101', """{101: {'uid': 101, 'emp_name': 'Hari', 'emp_sal': 100000}}
{'uid': 101, 'emp_name': 'Hari', 'emp_sal': 100000}
{101: {'uid': 101, 'emp_name': 'X', 'emp_sal': 100000}}
{}"""),
        ('{"uid": 1, "book_name": "Python", "book_author": "Guido van Rossum"}\n1', """{1: {'uid': 1, 'book_name': 'Python', 'book_author': 'Guido van Rossum'}}
{'uid': 1, 'book_name': 'Python', 'book_author': 'Guido van Rossum'}
{1: {'uid': 1, 'book_name': 'X', 'book_author': 'Guido van Rossum'}}
{}"""),
        ('{"uid": 1, "A":1, "B":1, "C":1, "D": 1}\n1', """{1: {'uid': 1, 'A': 1, 'B': 1, 'C': 1, 'D': 1}}
{'uid': 1, 'A': 1, 'B': 1, 'C': 1, 'D': 1}
{1: {'uid': 1, 'A': 'X', 'B': 1, 'C': 1, 'D': 1}}
{}"""),
        ('{"uid": 1, "A": 1, "B":1.0, "C":1, "D": "1"}\n1', """{1: {'uid': 1, 'A': 1, 'B': 1.0, 'C': 1, 'D': '1'}}
{'uid': 1, 'A': 1, 'B': 1.0, 'C': 1, 'D': '1'}
{1: {'uid': 1, 'A': 'X', 'B': 1.0, 'C': 1, 'D': '1'}}
{}"""),
    ])
    check('PPA Question 4', ppa_q4, [
        ('1', """1
5
3
1
[(1, 40), (2, 39), (3, 20), (4, 33), (5, 36)]
[(5, 36), (4, 33), (3, 20), (2, 39), (1, 40)]
[(3, 20), (4, 33), (5, 36), (2, 39), (1, 40)]
[(1, 40), (2, 39), (5, 36), (4, 33), (3, 20)]"""),
        ('2', """2
6
3
4
[(2, 36), (3, 20), (4, 40), (5, 39), (6, 33)]
[(6, 33), (5, 39), (4, 40), (3, 20), (2, 36)]
[(3, 20), (6, 33), (2, 36), (5, 39), (4, 40)]
[(4, 40), (5, 39), (2, 36), (6, 33), (3, 20)]"""),
        ('3', """1
5
2
1
[(1, 40), (2, 20), (3, 20), (4, 36), (5, 36)]
[(5, 36), (4, 36), (3, 20), (2, 20), (1, 40)]
[(2, 20), (3, 20), (4, 36), (5, 36), (1, 40)]
[(1, 40), (4, 36), (5, 36), (2, 20), (3, 20)]"""),
        ('4', """1
5
4
5
[(1, 36), (2, 36), (3, 20), (4, 20), (5, 40)]
[(5, 40), (4, 20), (3, 20), (2, 36), (1, 36)]
[(4, 20), (3, 20), (2, 36), (1, 36), (5, 40)]
[(5, 40), (2, 36), (1, 36), (4, 20), (3, 20)]"""),
        ('5', """1
5
1
5
[(1, 1), (2, 2), (3, 3), (4, 4), (5, 5)]
[(5, 5), (4, 4), (3, 3), (2, 2), (1, 1)]
[(1, 1), (2, 2), (3, 3), (4, 4), (5, 5)]
[(5, 5), (4, 4), (3, 3), (2, 2), (1, 1)]"""),
        ('6', """1
5
5
1
[(1, 5), (2, 4), (3, 3), (4, 2), (5, 1)]
[(5, 1), (4, 2), (3, 3), (2, 4), (1, 5)]
[(5, 1), (4, 2), (3, 3), (2, 4), (1, 5)]
[(1, 5), (2, 4), (3, 3), (4, 2), (5, 1)]"""),
    ])
    check('PPA Question 5', ppa_q5, [
        ("""1,4,7,10
1,3,5,7,9,10
1,2,4,6,8,10""", """4,0.4
6,0.6
6,0.6
3,0.3
2,0.2
3,0.3
2,0.2
10,1.0
1,0.1
1,0.1
0,0.0
0,0.0
3,0.3
3,0.3"""),
        ("""a,b,c,f,h
b,c,f,g,h,j
a,c,e,f,g,k""", """5,0.6
6,0.7
6,0.7
4,0.4
3,0.3
3,0.3
2,0.2
9,1.0
2,0.2
1,0.1
1,0.1
0,0.0
1,0.1
2,0.2"""),
        ("""1,1,4,4,5,5
1,1,5,5,9,10
1,1,4,4,5,5""", """3,0.6
4,0.8
3,0.6
2,0.4
2,0.4
3,0.6
2,0.4
5,1.0
0,0.0
1,0.2
0,0.0
0,0.0
2,0.4
0,0.0"""),
    ])
    print("All Week 6 PPA checks passed!")
