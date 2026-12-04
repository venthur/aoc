from itertools import product, pairwise


def task1(fn_or_input):

    WAYPOINTS = 'roygbv'

    # calculate all distances upfront
    dist = {}
    for a, b in product(WAYPOINTS, repeat=2):
        ai = WAYPOINTS.index(a)
        bi = WAYPOINTS.index(b)
        if bi <= ai:
            bi += len(WAYPOINTS)
        dist[(a, b)] = bi - ai

    try:
        with open(fn_or_input) as fh:
            data = fh.read().strip()
    except:
        data = fn_or_input.strip()

    d = 0
    pos = 'r'
    for next in data:
        d += dist[(pos, next)]
        pos = next

    return d

assert task1('obbvb') == 16
assert task1('roygbv') == 11
assert task1('vbgyor') == 30
assert task1('vvvvvv') == 35

print(task1('input.txt'))

