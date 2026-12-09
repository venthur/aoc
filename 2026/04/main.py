from itertools import product, zip_longest


def task1(fn):
    lines = []
    with open(fn) as fh:
        for line in fh:
            lines.append(line.strip())

    sum = 0
    for line in lines:
        chars = set(line) - set('?')
        if len(chars) <= 1:
            sum += 1
            continue
        stop = False
        for i in range(1, len(line)+1):
            sub = line[:i]
            wildcards = sub.count('?')
            for replacements in product(chars, repeat=wildcards):
                subnew = sub[:]
                for c2 in replacements:
                    subnew = subnew.replace('?', c2, count=1)
                new = len(line) * subnew
                for new, old in zip(new, line):
                    if new != old and old != '?':
                        break
                else:
                    sum += i
                    stop = True
                    break
            if stop:
                break

    return sum


def task2(fn):
    lines = []
    with open(fn) as fh:
        for line in fh:
            lines.append(line.strip())
    line = ''.join(lines)

    for l in range(1, len(line)+1):
        chunks = [line[i:i+l] for i in range(0, len(line), l)]
        zipped = list(zip_longest(*chunks))
        for z in zipped:
            if len(set(z) - set(['?', None])) > 1:
                break
        else:
            return l


assert task1('test_input.txt') == 16
print(task1('input.txt'))

assert task2('test_input2.txt') == 16
print(task2('input.txt'))
