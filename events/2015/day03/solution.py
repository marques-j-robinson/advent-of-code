from lib.file_system import read_input_data

data = read_input_data('2015', 'day03')

houses = set()

x = 0
y = 0

houses.add(f"{x},{y}")

for i in data:
    if i == '>':
        x += 1
    elif i == '<':
        x -= 1
    elif i == '^':
        y += 1
    elif i == 'v':
        y -= 1
    houses.add(f"{x},{y}")

print(houses)

print(f"PART_1: {len(houses)} have received at least one present")