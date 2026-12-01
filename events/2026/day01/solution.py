from lib.file_system import read_input_data
from lib.data_transmutation import strings_to_nums
from lib.math import multiply_list

data = read_input_data('2026', 'day01')
data = strings_to_nums(data, split_by="\n")

qtys = []

def is_num_in_qtys(num):
    return len([i for i in qtys if i[0] == num]) == 0

for idx, num in enumerate(data):
    count = 1
    if is_num_in_qtys(num):
        for n in data[idx+1:]:
            if n==num:
                count += 1
        qtys.append((num, count)) 

most_common = [i[0] for i in sorted(qtys, key=lambda x: x[1], reverse=True)[:3]]
least_common = [i[0] for i in sorted(qtys, key=lambda x: x[1])[:3]]

print(f"PART_1: The product of the three most common IDs is {multiply_list(most_common)}")
print(f"PART_2: The product of the three least common IDs is {multiply_list(least_common)}")