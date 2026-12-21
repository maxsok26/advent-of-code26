from pathlib import Path
import re
from typing import OrderedDict
import numpy as np

raw_data=[]


def newRaw(size, index, coef):
    raw = [0] * size
    raw[index] = coef
    return raw

def newRaw2(size, index1, coef1, index2, coef2):
    raw = [0] * size
    raw[index1] = coef1
    raw[index2] = coef2
    return raw

def newRaw3(size, index1, coef1, index2, coef2, index3, coef3):
    raw = [0] * size
    raw[index1] = coef1
    raw[index2] = coef2
    raw[index3] = coef3
    return raw

def vectorize(key, instr, w2i, i2w, all_instructions):
    def checkVar(var):
        if var not in w2i:
            print(f"Adding variable: {var}")
            w2i[var] = len(w2i)
            i2w[len(i2w)] = var
            print(f"new len: {len(w2i)}")

    raws ={} 
    numbers ={} 

    m = re.fullmatch(r"at (\d+),(\d+)", instr)
    if m:
        for i in range(2):
            raws[i]=newRaw(len(w2i), w2i[key], 1)
            numbers[i] = int(m.group(i +1))
        return raws, numbers

    m = re.fullmatch(r"([+-]\d+),([+-]\d+) from (\w+)", instr)
    if m:
        var2 = m.group(3)
        checkVar(var2)
        for i in range(2):
            raws[i]=newRaw2(len(w2i), w2i[key], 1, w2i[var2], -1 )
            numbers[i] = int(m.group(i +1))
        return raws, numbers

    m = re.fullmatch(r"between (\w+) and (\w+)", instr)
    if m:
        var2 = m.group(1)
        var3 = m.group(2)
        checkVar(var2)
        checkVar(var3)
        for i in range(2):
            raws[i]=newRaw3(len(w2i), w2i[key], 2, w2i[var2], -1, w2i[var3], -1 )
            numbers[i]=0
        return raws, numbers

    assert False, (f"Instruction not recognized: {instr}")

def makeHomogeneous(matrix, size):
    assert len(matrix) > 1
    for row in matrix:
        print(len(row), size)
        #print(row)
        while len(row) < size:
            row.append(0)

def convertToMatrix(all_instructions, keys):
    matrix ={0:[], 1:[]}
    b ={0:[], 1:[]}
    nvars = len(keys)
    w2i = {}
    i2w = {}
    for i, key in enumerate(keys):
        w2i[key] = i
        i2w[i] = key
    for key,value in all_instructions:
        raws,numbers = vectorize(key, value, w2i, i2w, all_instructions)
        for i in range(2):
            matrix[i].append(raws[i])
            b[i].append(numbers[i])
    for i in range(2):
        makeHomogeneous(matrix[i], len(w2i))
    return (
        np.array(matrix[0], dtype=float), 
        np.array(b[0], dtype=float),
        np.array(matrix[1], dtype=float), 
        np.array(b[1], dtype=float), 
        w2i, i2w
    )

# Main
all_instructions = []
seen = set() 
keys = []

#input_file = Path(__file__).parent / "day07.test"
input_file = Path(__file__).parent / "day07.txt"
with open(input_file, 'r', encoding="utf-8") as file:
    for line in file:
        raw_data.append(line.strip())
        parts = line.strip().split(' is ')
        all_instructions.append((parts[0], parts[1].strip()))
        if parts[0] not in seen:
            keys.append(parts[0])
            seen.add(parts[0])
Ax,bx,Ay,by,w2i,i2w= convertToMatrix(all_instructions, keys)
print(f"w2i: {w2i}")

#X = np.linalg.solve(Ax, bx)
#Y = np.linalg.solve(Ay, by)
X, residuals_x, rank_x, _ = np.linalg.lstsq(Ax, bx, rcond=None)
Y, residuals_y, rank_y, _ = np.linalg.lstsq(Ay, by, rcond=None)

tgt = "X"
#tgt = "SHOVEL"
print(f"Solution for {tgt}: X={X[w2i[tgt]]}, Y={Y[w2i[tgt]]}")


#Final coordinates for between C and MJ: (14770.0, 18422.0)