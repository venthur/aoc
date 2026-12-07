from itertools import permutations


def task1(fn):
    trees = set()
    with open(fn) as fh:
        for row, line in enumerate(fh):
            for col, char in enumerate(line):
                if char == '#':
                    trees.add((row, col))

    counter = 0
    for t1, t2 in permutations(trees, 2):
        # only consider t1 being strictly upper-left to t2 AND
        # squares
        if (
            t1[0] < t2[0] and t1[1] < t2[1] and
            t2[0] - t1[0] == t2[1] - t1[1]
        ):

            if (t1[0], t2[1]) in trees and (t2[0], t1[1]) in trees:
                counter += 1

    return counter


def task2(fn):
    trees = set()
    with open(fn) as fh:
        for row, line in enumerate(fh):
            for col, char in enumerate(line):
                if char == '#':
                    trees.add((row, col))

    counter = 0
    for t1, t2 in permutations(trees, 2):
        # the boring case
        # only consider t1 being strictly upper-left to t2 AND
        # squares
        if (
            t1[0] < t2[0] and t1[1] < t2[1] and
            t2[0] - t1[0] == t2[1] - t1[1]
        ):

            if (t1[0], t2[1]) in trees and (t2[0], t1[1]) in trees:
                counter += 1
        # the rotated case
        # only consider t1 being strictly upper-left to t2 AND
        # squares
        if t1[0] < t2[0] and t1[1] < t2[1]:
            rowdiff = t2[0] - t1[0]
            coldiff = t2[1] - t1[1]
            t3 = t1[0] + coldiff, t1[1] - rowdiff
            t4 = t2[0] + coldiff, t2[1] - rowdiff
            if t3 in trees and t4 in trees:
                counter += 1

    return counter


assert task1('test_input1.txt') == 1
print(task1('input.txt'))

assert task2('test_input1.txt') == 5
assert task2('test_input2.txt') == 196
assert task2('input.txt') > 2543
print(task2('input.txt'))
