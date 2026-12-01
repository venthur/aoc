from collections import Counter

def task1(fn):
    numbers = []
    with open(fn) as fh:
        for line in fh:
            n = int(line.strip())
            numbers.append(n)
    c = Counter(numbers)
    mc = c.most_common(3)
    return mc[0][0] * mc[1][0] * mc[2][0]


def task2(fn):
    numbers = []
    with open(fn) as fh:
        for line in fh:
            n = int(line.strip())
            numbers.append(n)
    c = Counter(numbers)
    mc = c.most_common()[-3:]
    return mc[0][0] * mc[1][0] * mc[2][0]


assert task1('test_input.txt') == 186276
print(task1('input.txt'))


assert task2('test_input.txt') == 193050
print(task2('input.txt'))
