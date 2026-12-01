with open('./2025/Day01/input.txt', 'r') as f:
    lines: str = f.read().splitlines()

pointer = 50
ans = 0

for turn in lines:
    direction, distance = turn[0], int(turn[1:])
    
    if distance > 99: 
        divmod()
        distance = distance % 100
    
    if direction == "R":
        pointer += distance
    elif direction == "L":
        pointer -= distance
    
    if pointer > 99:
        ans += 1
        pointer = 0 + (pointer - 100)
    elif pointer < 0:
        ans += 1
        pointer = 100 + pointer
            
print(ans)