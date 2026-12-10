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


assert task1('test_input.txt') == 4268
print(task1('input.txt'))
