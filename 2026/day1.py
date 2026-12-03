from collections import Counter
from functools import reduce
from operator import mul

from utils import read_input

def day1() -> tuple[int, int]:
    def compute(items: list[tuple[str, int]]) -> int:
        vals = (int(item[0]) for item in items)
        return reduce(mul, vals)
    counter =Counter(read_input(1))
    top = counter.most_common(3)
    print(top)
    part1 = compute(top)
    bottom = counter.most_common()[-3:]
    print(bottom)
    part2 = compute(bottom)
    return (part1, part2)


if __name__ == '__main__':
    part1, part2 = day1()
    print("Part1:", part1)
    print("Part2:", part2)
    
