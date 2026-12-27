from pathlib import Path


def invert_expression(expression, y):
    #import pdb; pdb.set_trace()
    xall = set()
    if " if " in expression:
        tokens = expression.split(" if ")
        assert len(tokens) == 2, f"Unexpected conditional expression: {expression}"
        body, condition = tokens
        x = invert_simple(body, y)
        if condition_holds(condition, x):
            xall.add(x)
        if  not condition_holds(condition, y):
            xall.add(y)
        return xall
    else:
        x = invert_simple(expression, y)
        return set([x])

def invert_simple(expression, y):
    tokens = expression.split(" ")
    assert len(tokens) == 3, f"Unexpected simple expression: {expression}"

    left, operator, right = tokens
    if left == "acc":
        value = int(right)
        if operator == "+":
            return y - value
        if operator == "-":
            return y + value
    elif right == "acc":
        value = int(left)
        if operator == "+":
            return y - value
        if operator == "-":
            return value - y

    raise ValueError(f"Unsupported simple expression: {expression}")


def condition_holds(condition, acc):
    tokens = condition.split(" ")
    assert len(tokens) == 3, f"Unexpected condition: {condition}"

    left, operator, right = tokens
    assert left == "acc", f"Unsupported condition: {condition}"
    value = int(right)
    if operator == "<":
        return acc < value
    if operator == ">":
        return acc > value

    raise ValueError(f"Unsupported condition: {condition}")


# MAIN
acc = set([2026])
lines = Path("day11.txt").read_text().splitlines()

for line in reversed(lines):
    if line:
        print(f"Processing line: {line}")
        tokens = line.split(" = ")
        assert len(tokens) == 2, f"Unexpected line format: {line}"
        assert tokens[0] == "acc", f"Unexpected line format: {line}"

        new_acc = set()
        while acc:
            y = acc.pop()
            x = invert_expression(tokens[1], y)
            new_acc = new_acc.union(x)
        acc = new_acc
        #print(f"Updated acc: {acc}")

print(len(acc))

