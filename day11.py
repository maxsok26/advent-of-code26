from pathlib import Path

# MAIN
acc = 2026
for line in Path("day11.txt").read_text().splitlines():
    if line:
        tokens = line.split(' = ')
        assert len(tokens) == 2, f"Unexpected line format: {line}"
        assert tokens[0] == 'acc', f"Unexpected line format: {line}"
        expression = tokens[1]
        if " if " in expression:
            expression += " else acc"
        acc = eval(expression, {"__builtins__": {}}, {"acc": acc})
print(f"Final accumulator value: {acc}")
