from pathlib import Path

ids={}
input_file = Path(__file__).with_suffix('.txt')
with open(input_file, 'r', encoding="utf-8") as file:
	for line in file:
		ids[int(line)] = ids.get(int(line), 0) + 1
sorted_ids = sorted(ids.items(), key=lambda x: x[1], reverse=True)  
print("most frequent:", sorted_ids[0:4])
print(sorted_ids[0][0] * sorted_ids[1][0] * sorted_ids[2][0])
sorted_ids = sorted(ids.items(), key=lambda x: x[1], reverse=False)  
print("least frequent:", sorted_ids[0:4])
print(sorted_ids[0][0] * sorted_ids[1][0] * sorted_ids[2][0])