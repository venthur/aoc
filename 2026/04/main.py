def task1(fn):
    lines = []
    with open(fn) as fh:
        for line in fh:
            lines.append(line.strip())

    for line in lines:
        print(line)
        for i in range(1, len(line)+1):
            sub = line[:i]
            new = len(line) * sub
            if new.startswith(line):
                print(i)
                break

assert task1('test_input.txt') == 16
print(task1('input.txt'))
