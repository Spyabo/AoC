with open('./2026/Day02/testinput.txt', 'r') as f:
    lines: str = f.read().splitlines()

waypoints = [c for c in 'roygbv']

for line in lines:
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