with open('./2026/Day02/input.txt', 'r') as f:
    lines: str = f.read().splitlines()

waypoints = [c for c in 'roygbv']
elf_modified = []

for line in lines:
    distance = 0
    new_instructions: str = ''
    line = [c for c in line]
    cur_distance = 6
    while len(line):
        cur_pos = cur_distance%6
        cur_colour = waypoints[cur_pos]
        if cur_colour in line:
            new_instructions += cur_colour
            line.remove(cur_colour)
            distance += cur_distance
        else:
            cur_distance -= 1
    elf_modified.append(new_instructions)
    
for line in elf_modified:
    print(line)
    distance = 0
    for instruction in line:
        cur_pos = distance%6
        next_pos = waypoints.index(instruction)
        if next_pos == cur_pos:
            distance += 6
        elif next_pos - cur_pos < 0:
           distance += 6 + next_pos - cur_pos
        else:
            distance += next_pos - cur_pos
        # print(waypoints[cur_pos], waypoints[next_pos], distance)
    ans = distance
    print(ans)