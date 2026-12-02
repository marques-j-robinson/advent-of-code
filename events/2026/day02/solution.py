from lib.file_system import read_input_data

instructions = read_input_data('2026', 'day02')
pattern = 'roygbv'
distance = 0

for i in instructions:
    steps = pattern.find(i)
    if steps == 0:
        steps = 6
    distance += steps
    pattern = "".join([pattern[steps:], pattern[:steps]])

print(f"PART_1: The distance the robot traveled was: {distance}")

pattern = 'roygbv'
furthest_distance = 0
sorted_instructions = []

for p in pattern[:1] + pattern[1:][::-1]:
    indices = [i for i, char in enumerate(instructions) if char == p]
    for i in indices:
        sorted_instructions.append(instructions[i])

for i in sorted_instructions:
    steps = pattern.find(i)
    if steps == 0:
        steps = 6
    furthest_distance += steps
    pattern = "".join([pattern[steps:], pattern[:steps]])

print(f"PART_2: The furthest distance the robot can traveled was: {furthest_distance}")
