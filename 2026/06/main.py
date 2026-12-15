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
        print(neighbours)
        print()
        # get all border nodes, these are the ones that have less than 4
        # neighbours
        minn = min([len(v) for _, v in neighbours.items()])
        border = [k for k, v in neighbours.items() if len(v) == minn]
        print(border)
        if not border:
            break

        # remove them
        for n in border:
            neighbours.pop(n)

        for k, v in neighbours.items():
            neighbours[k] -= set(border)

        print(neighbours)
        print()


    return list(neighbours.keys())[0]




assert task1('test_input.txt') == 6
print(task1('input.txt'))
