from itertools import batched, zip_longest
from utils import read_input

def minimum_pattern(barcode: str) -> int:
    chars = set(barcode) - {"?"}
    if len(chars) <= 1:
        return 1
    for size in range(2, len(barcode) + 1):
        all_good = True
        for chars in zip_longest(*batched(barcode, size), fillvalue="?"):
            unique_chars = set(chars) - {"?"}
            if len(unique_chars) > 1:
                #more than 1 unique char in this position: can't build a pattern
                all_good = False
                break
        if all_good:
            return size
    raise ValueError("Bug in your algo, boyo")


def part1(barcodes: list[str]) -> int:
    res = 0
    for barcode in barcodes:
        res += minimum_pattern(barcode)
    return res


if __name__ == '__main__':
    data = read_input(4)
    # print("Part 1:", part1(data))
    part2 = "".join(data)
    print(len(part2))
    print(part2)
    print("Part 2:", part1([part2]))