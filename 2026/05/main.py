from itertools import product


def calc(n, keys):
    for key in keys:
        if '*' in key:
            n *= int(key[1:])
        elif '/' in key:
            n //= int(key[1:])
        elif '->' in key:
            a, b = key.split('->')
            n = int(str(n).replace(a, b))
        elif 'oct' in key:
            n = int(oct(n)[2:])
        elif 'bksp' in key:
            if n < 10:
                n = 0
            else:
                n = int(str(n)[:-1])
        else:
            n = 10 * n + int(key)

    return n


def task1(fn):
    with open(fn) as fh:
        keys = fh.read().split()
        keys = [k[1:-1] for k in keys]

    unique_results = set()
    for i in range(4):
        for combo in product(keys, repeat=i):
            res = calc(0, combo)
            unique_results.add(res)

    return sum(unique_results)


def calc2(n, key):
    if '*' in key:
        n2 = n * int(key[1:])
        if n2 <= 9999:
            n = n2
    elif '/' in key:
        n2 = n // int(key[1:])
        if n2 <= 9999:
            n = n2
    elif '->' in key:
        a, b = key.split('->')
        n2 = int(str(n).replace(a, b))
        if n2 <= 9999:
            n = n2
    elif 'oct' in key:
        n2 = int(oct(n)[2:])
        if n2 <= 9999:
            n = n2
    elif 'bksp' in key:
        if n < 10:
            n = 0
        else:
            n = int(str(n)[:-1])
    else:
        n2 = 10 * n + int(key)
        if n2 <= 9999:
            n = n2
    return n


def task2(fn):
    with open(fn) as fh:
        keys = fh.read().split()
        keys = [k[1:-1] for k in keys]

    result_sets = [{0}]
    while True:
        result = set()
        for v in result_sets[-1]:
            for key in keys:
                res = calc2(v, key)
                result.add(res)
        result_sets.append(result)
        if result_sets[-1] == result_sets[-2]:
            return sum(result_sets[-1])

assert task1('test_input.txt') == 4268
print(task1('input.txt'))

assert task2('test_input.txt') == 35332647
print(task2('input.txt'))

