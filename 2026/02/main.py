from itertools import product

WAYPOINTS = 'roygbv'

# calculate all distances upfront
DIST = {}
for a, b in product(WAYPOINTS, repeat=2):
    ai = WAYPOINTS.index(a)
    bi = WAYPOINTS.index(b)
    if bi <= ai:
        bi += len(WAYPOINTS)
    DIST[(a, b)] = bi - ai


def task1(fn_or_input):
    try:
        with open(fn_or_input) as fh:
            data = fh.read().strip()
    except:
        data = fn_or_input.strip()

    d = 0
    pos = 'r'
    for next in data:
        d += DIST[(pos, next)]
        pos = next

    return d


def task2(fn_or_input):

    try:
        with open(fn_or_input) as fh:
            data = fh.read().strip()
    except:
        data = fn_or_input.strip()

    # re-arrange to longest distance
    data2 = ''
    for w in WAYPOINTS[0] + WAYPOINTS[1:][::-1]:
        c = data.count(w)
        data2 += c*w
    data = data2

    d = 0
    pos = 'r'
    for next in data:
        d += DIST[(pos, next)]
        pos = next

    return d


assert task1('obbvb') == 16
assert task1('roygbv') == 11
assert task1('vbgyor') == 30
assert task1('vvvvvv') == 35
print(task1('input.txt'))

assert task2('rybryb') == 32
assert task2('vrvbvg') == 33
assert task2('groovyyoyo') == 55
assert task2('roygbvroygbvroygbv') == 103
print(task2('input.txt'))
