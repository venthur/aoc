from collections import deque

def bfs(graph, node):
    queue = deque()
    explored = set()
    explored.add(node)
    queue.append((node, 0))
    while queue:
        n, i = queue.popleft()
        for neighbor in graph[n]:
            if neighbor not in explored:
                explored.add(neighbor)
                queue.append((neighbor, i+1))
    return i

def task1(fn):
    graph = dict()
    with open(fn) as fh:
        for line in fh:
            a, rest = line.split('-')
            a = int(a)
            rest = [int(i) for i in rest.split(',')]
            graph[a] = rest
            for r in rest:
                if r not in graph:
                    graph[r] = [a]
                else:
                    graph[r].append(a)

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

    lowest, node = None, None
    for k, _ in graph.items():
        max_dist = bfs(graph, k)
        if lowest is None or max_dist < lowest:
            lowest = max_dist
            node = k

    return node


assert task1('test_input.txt') == 6
print(task1('input.txt'))
