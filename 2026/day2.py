from itertools import product
from collections import Counter

input = "gogggvgoygogooooygggvyvrovogrovgyooyyrgggovogvogroryvorrgorrovvogvgogvroygoygvvovvgvroygoyrgvovvgoovyyrrroyvovvogrgvoorgggoovoyvvoogggrvroogyryygyyrogroorgogrgvyrvooyvvoggvgoygroogrovrgygggoygovgvvyrvvvovovorgggooorgvvgrrgyvgyoyogvgoyyovgoyrvvogvyvovoovoogrvggoggoooyoorgorrgrrvyrvyyggorggoogyrgyoovrgrgogorgyoovvrrovooorrovvorrryrvvorryrvgggvogrorrvoroggovvggoovovgoygvgrvgooorvvooooyyoogvroyrgorggrggogyygogggggyrogygrvgrooovoooorvoyrovvgygororvvvvrovroygyogryoogyyogogvygyororrgvgrggorgggvvvogrygrroyvoorovrovvgorgvygrvvovoyvovggyovoygggovrooygggovggogvrgvgrooogooooyoovrrgggggoogvyorvorvgggggyroryogrrgryoyvrgvgorgogoogovyvvyggvgrgroyrvgggogovvvovgrvvgooogggyvrggyrovvggrvvgggrrrvgvgoorvgogvryrvorvrvgoyoogoovgvgyygggyvgvyggoogrvoogovoyryvvvvgvrogovyovorrorgggyvvvvvgyvgvrgyvggvyggrogogrogoyrogoogoyoyovygoggvrgogovoggyyrgogggrggvoorvyooogyorooggrvyyogryggogrovvgvyvgyooovggrgyrrgovvgyroovyovggvyygggrgvrrggvvyggvvoovvvrovyvvgvovogrgvgvogoyrvovvogovgyvroorvgyovoyvgoooorgogrooyg"

pattern = "roygbv"

distances = {}

for from_, to_ in product(enumerate(pattern), repeat=2):
    i, a = from_
    j, b = to_
    dist = j - i
    if dist <=0: dist += 6
    distances[(a, b)] = dist

longest_distance = {}

for idx, from_ in enumerate(pattern):
    longest_distance[from_] = list(reversed(pattern[idx+1:] + pattern[:idx+1]))


def part1():
    current = pattern[0]
    total_distance = 0
    for next in input:
        total_distance += distances[(current, next)]
        current = next
    return total_distance


def part2():
    current = pattern[0]
    remaining = Counter(input)
    def best_remaining(from_: str) -> str:
        for candidate in longest_distance[from_]:
            if remaining[candidate] > 0:
                return candidate
        raise ValueError("No remaining letters in input")

    total_distance = 0
    while remaining.total() > 0:
        next = best_remaining(current)
        total_distance += distances[(current, next)]
        remaining[next] -= 1
        current = next
    return total_distance

if __name__ == '__main__':
    print("Part 1:", part1())
    print("Part 2:", part2())
