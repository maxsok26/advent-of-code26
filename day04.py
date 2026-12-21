from pathlib import Path

def match_words(a,b):
    #print("matching", a, b)
    assert(len(a)==len(b))
    a=list(a)

    for i in range(len(a)):
        if a[i]=='?':
            a[i]=b[i]
        if (
            b[i]!='?'
            and a[i]!=b[i]
        ):
            return None
    return "".join(a)

def isperiodic(c,line):
    #print("checking", line, c)
    subword = line[:c]
    checked_len=c
    while checked_len < len(line):
        next_len=min(c,len(line)-checked_len)
        next_subword = line[checked_len:checked_len+next_len]
        instruction = match_words(next_subword, subword[0:next_len])
        if instruction is None:
            return False
        else:
            subword = instruction
        
        checked_len += c
    return True

def count_instructions(line):
    for c in range(1,len(line)):
        if isperiodic(c,line):
            print(line, c)
            return c
    print(line,len(line))
    return len(line)

# main
n_instructions = 0
input_file = Path(__file__).with_suffix('.txt')
#input_file = Path(__file__).parent / "day04b.txt"
single_barcode = ""
with open(input_file, 'r', encoding="utf-8") as file:
    for line in file:
        n_instructions += count_instructions(line.rstrip("\n"))
        single_barcode += line.rstrip("\n")
print(n_instructions)
print(single_barcode)
print(count_instructions(single_barcode))

