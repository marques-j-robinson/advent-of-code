from lib.file_system import read_input_data
from lib.data_transmutation import strings_to_nums

data = read_input_data('2026', 'day01')
data = strings_to_nums(data, split_by="\n")

qtys = []

for idx, num in enumerate(data):
    count = 1
    if len([i for i in qtys if i[0] == num]) == 0:
        for n in data[idx+1:]:
            if n==num:
                count += 1
        qtys.append((num, count)) 

most_common = sorted(qtys, key=lambda x: x[1], reverse=True)[:3]
p1 = 1
for i in most_common:
    p1 *= i[0]
print(f"PART_1: The product of the three most common id's is {p1}")