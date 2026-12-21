import re

def press_button_engine(b, number):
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

def press_button(b, number):
    value = press_button_engine(b, number)
    if value>9999:
        return number
    return value

def apply_buttons_set(buttons, numset):
    res = set()
    for b in buttons:
        for n in numset:
            res.add(press_button(b, n))
    return res

buttons= ['[7]', '[*5]', '[1->9]', '[/3]', '[oct]', '[0->5]', '[9]', '[*9]', '[bksp]']

assert press_button('[7]', 0) == 7
assert press_button('[*5]', 7) == 35
assert press_button('[1->9]', 35) == 35
assert press_button('[/3]', 35) == 11
assert press_button('[oct]', 11) == 13
assert press_button('[0->5]', 13) == 13
assert press_button('[9]', 13) == 139
assert press_button('[*9]', 139) == 139*9
assert press_button('[bksp]', 1251) == 125

numbers = set()
new_numbers= set([0])
niter = 0
while new_numbers != numbers:
    numbers = new_numbers
    new_numbers = apply_buttons_set(buttons, numbers)
    niter += 1
    print(niter, len(new_numbers) )
print("sum=", sum(new_numbers))