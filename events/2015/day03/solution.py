from lib.file_system import read_input_data

data = read_input_data('2015', 'day03')

y1_houses = set()
y2_houses = set()

x = 0
y = 0
y1_houses.add(f"{x},{y}")

s1 = {'x': 0, 'y': 0}
s2 = {'x': 0, 'y': 0}
y2_houses.add(f"{s1['x']},{s1['y']}")

for idx, i in enumerate(data):
    if i == '>':
        x += 1
    elif i == '<':
        x -= 1
    elif i == '^':
        y += 1
    elif i == 'v':
        y -= 1
    y1_houses.add(f"{x},{y}")

    if idx%2==0:
        if i == '>':
            s1['x'] += 1
        elif i == '<':
            s1['x'] -= 1
        elif i == '^':
            s1['y'] += 1
        elif i == 'v':
            s1['y'] -= 1
        y2_houses.add(f"{s1['x']},{s1['y']}")
    else:
        if i == '>':
            s2['x'] += 1
        elif i == '<':
            s2['x'] -= 1
        elif i == '^':
            s2['y'] += 1
        elif i == 'v':
            s2['y'] -= 1
        y2_houses.add(f"{s2['x']},{s2['y']}")


print(f"PART_1: {len(y1_houses)} houses have received at least one present")
print(f"PART_2: {len(y2_houses)} houses have received at least one present")