from pathlib import Path

def calc_distance(text):
    prev_order=0
    distance=0
    for char in text:
        this_order=order[char]
        this_distance=(this_order-prev_order) % 6 
        this_distance = 6 if this_distance==0 else this_distance
        distance+=this_distance
        prev_order=this_order
    return distance

input_file = Path(__file__).with_suffix('.txt')
text= input_file.read_text()
#text='vvvvvv'
order= {'r':6, 'o':1, 'y':2, 'g':3, 'b':4, 'v':5}
distance=calc_distance(text)
print (distance)

print ('rearrange')
sorted_text = ''.join(sorted(text, key=order.__getitem__, reverse=True))
#print(sorted_text)
print (calc_distance(sorted_text))