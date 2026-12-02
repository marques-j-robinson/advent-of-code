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