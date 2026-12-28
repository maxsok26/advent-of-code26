from pathlib import Path


def prepare_expression(expression):
    if " if " in expression:
        body, condition = expression.split(" if ", 1)
        return prepare_simple(body), prepare_condition(condition)
    return prepare_simple(expression), None


def prepare_simple(expression):
    tokens = expression.split(" ")
    assert len(tokens) == 3, f"Unexpected simple expression: {expression}"

    left, operator, right = tokens
    if left == "acc":
        value = int(right)
        if operator == "+":
            return "subtract", value
        if operator == "-":
            return "add", value
    elif right == "acc":
        value = int(left)
        if operator == "+":
            return "subtract", value
        if operator == "-":
            return "subtract_from", value

    raise ValueError(f"Unsupported simple expression: {expression}")


def prepare_condition(condition):
    tokens = condition.split(" ")
    assert len(tokens) == 3, f"Unexpected condition: {condition}"

    left, operator, right = tokens
    assert left == "acc", f"Unsupported condition: {condition}"
    return operator, int(right)


def invert_expression(prepared, y):
    operation, condition = prepared
    xall = set()
    x = invert_simple(operation, y)
    if condition is not None:
        if condition_holds(condition, x):
            xall.add(x)
        if not condition_holds(condition, y):
            xall.add(y)
    else:
        xall.add(x)
    return xall


def invert_simple(operation, y):
    kind, value = operation
    if kind == "subtract":
        return y - value
    if kind == "add":
        return y + value
    if kind == "subtract_from":
        return value - y
    raise ValueError(f"Unsupported operation: {operation}")


def condition_holds(condition, acc):
    operator, value = condition
    if operator == "<":
        return acc < value
    if operator == ">":
        return acc > value

    raise ValueError(f"Unsupported condition: {condition}")


# MAIN
acc = set([2026])
lines = Path("day11.txt").read_text().splitlines()
instructions = []

for line in reversed(lines):
    if line:
        tokens = line.split(" = ")
        assert len(tokens) == 2, f"Unexpected line format: {line}"
        assert tokens[0] == "acc", f"Unexpected line format: {line}"
        instructions.append(prepare_expression(tokens[1]))

for i,instruction in enumerate(instructions):
    new_acc = set()
    while acc:
        y = acc.pop()
        x = invert_expression(instruction, y)
        new_acc.update(x)
    acc = new_acc
    print(f"Updated acc after instruction {i}: {len(acc)}")

print(len(acc))

