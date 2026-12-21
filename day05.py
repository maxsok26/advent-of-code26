import re

def press_button(b, number):
    #print("pressed", b)
    # octal 
    if b=='[oct]':
        return int(format(number,'o'))
    # replace digits
    m = re.fullmatch(r"\[(\d)->(\d)\]", b)
    if m:
        target = int(m.group(1))
        value = int(m.group(2))
        new_number = int(str(number).replace(str(target), str(value)))
        return new_number
    # multipy
    m = re.fullmatch(r"\[\*(\d)\]", b)
    if m:
        return number * int(m.group(1))
    # divide
    m = re.fullmatch(r"\[/(\d)\]", b)
    if m:
        return number // int(m.group(1))
    # backspace
    if b=='[bksp]':
        return int(str(number)[:-1]) if number>9 else 0
    # append digit
    m = re.fullmatch(r"\[(\d)\]", b)
    if m:
        return int(str(number)+m.group(1))
    assert False


buttons= ['[7]', '[*5]', '[1->9]', '[/3]', '[oct]', '[0->5]', '[9]', '[*9]', '[bksp]']

assert press_button('[7]', 0) == 7
assert press_button('[*5]', 7) == 35
assert press_button('[1->9]', 35) == 35
assert press_button('[/3]', 35) == 11
assert press_button('[oct]', 11) == 13
assert press_button('[0->5]', 13) == 13
assert press_button('[9]', 13) == 139
assert press_button('[*9]', 139) == 1251
assert press_button('[bksp]', 1251) == 125

number = 0
possible = set()
for b in buttons:
    possible.add(press_button(b, number))
print(possible)

possible2 = set()
for b in buttons:
    for p in possible:
        possible2.add(press_button(b, p))
print(possible2)

possible3 = set()
for b in buttons:
    for p in possible2:
        possible3.add(press_button(b, p))
print(possible3)
print("sum=", sum(possible3))