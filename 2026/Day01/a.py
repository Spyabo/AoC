with open('./2026/Day01/input.txt', 'r') as f:
    lines: str = f.read().splitlines()

from collections import Counter

ans = (lambda p: [p := p * int(num) for num, _ in Counter(lines).most_common()[:-4:-1]])(1)[-1]
print(ans)