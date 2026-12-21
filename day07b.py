from pathlib import Path
import re

raw_data=[]

def create_instr(tgt, prev):
    for line in raw_data:
        if tgt in line:
            if prev in line:
                continue
                        
def hasNoCapitals(str):
    return not any(c.isupper() for c in str)

def isComplex(instr):
   m = re.fullmatch(r"between (\w+) and (\w+)", instr) 
   return m is not None

def lookup_instr(tgt, prev, all_instructions):
    if tgt in all_instructions:
        return all_instructions[tgt]
    return create_instr(tgt, prev)    

def findCoords(tgt, instr, all_instructions):
    print(tgt," is ", instr)
    m = re.fullmatch(r"at (\d+),(\d+)", instr)
    if m:
        return int(m.group(1)), int(m.group(2))

    m = re.fullmatch(r"between (\w+) and (\w+)", instr)
    if m:
        x1,y1 = findCoords(m.group(1),
                           lookup_instr(m.group(1),all_instructions ), 
                           all_instructions)
        x2,y2 = findCoords(m.group(2),
                           lookup_instr(m.group(2),all_instructions), 
                           all_instructions)
        #print(f"Coordinates for {instr}: ({x1}, {y1}) and ({x2}, {y2})")
        return (x1 + x2) / 2, (y1 + y2) / 2

    m = re.fullmatch(r"([+-]\d+),([+-]\d+) from (\w+)", instr)
    if m:
        x,y = findCoords(m.group(3), 
                         lookup_instr(m.group(3), all_instructions),
                         all_instructions)
        xx,yy = x + int(m.group(1)), y + int(m.group(2))
        print(f"Processing {instr}: {m.group(3)}: ({x}, {y}) adjusted to ({xx}, {yy})")
        return xx,yy

    print(f"Instruction not recognized: {instr}")
    return None, None

def resolve_instructions(resolved, unresolved):
    for key, value in unresolved.items():
        x,y = findCoords(key, value, resolved + unresolved)
        if x is not None and y is not None:
            resolved[key] = f"at {x},{y}"
            if isComplex(value) and not hasNoCapitals(value):
                assert False, f"Complex instruction with capitals found for {key}"
            # safe to remove
            del unresolved[key]
        if key in resolved:
            

            m = re.fullmatch(r"at (\d+),(\d+)", value)
            assert m is not None, f"Expected coordinate format for {key}"
            unresolved[f"{m.group(1)},{m.group(2)}"] = value
            if m:
                return int(m.group(1)), int(m.group(2))

# Main
all_instructions = {}

#input_file = Path(__file__).parent / "day07.test"
input_file = Path(__file__).parent / "day07.txt"
with open(input_file, 'r', encoding="utf-8") as file:
    for line in file:
        raw_data.append(line.strip())
        parts = line.strip().split(' is ')
        all_instructions[parts[0]] = parts[1].strip()
remaining = all_instructions.copy()
resolve_instructions(resolved,unresolved)

tgt = "X"
instr = all_instructions[tgt]
x,y=findCoords(tgt, instr, all_instructions)
print(f"Final coordinates for {instr}: {int(x)},{int(y)}")

#Final coordinates for between C and MJ: (14770.0, 18422.0)