def task1(fn):
    graph = dict()
    with open(fn) as fh:
        for line in fh:
            a, rest = line.split('-')
            a = int(a)
            rest = [int(i) for i in rest.split(',')]
            graph[a] = rest

    neighbours = dict()
    for k, v in graph.items():
        if k not in neighbours:
            neighbours[k] = set(v)
        else:
            neighbours[k].union((set(v)))
        for i in v:
            if i not in neighbours:
                neighbours[i] = {k}
            else:
                neighbours[i].add(k)

    while len(neighbours) > 1:

    res = 0
    node = None
    for k, v in neighbours.items():
        if len(v) >= res:
            print(k, v)
            node = k
            res = len(v)

    return node




assert task1('test_input.txt') == 6
print(task1('input.txt'))
