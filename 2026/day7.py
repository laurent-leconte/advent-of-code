from collections import deque, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from typing import Literal
import re

from utils import read_input

# Part 1

NodeType = Literal["leaf", "from", "between", "reverse_between"]

@dataclass
class Node:
    type_: NodeType
    name: str
    value: tuple[int, int] | None = None
    offset: tuple[int, int] | None = None
    children: list[str] | None = None

    def compute_value(self, children_values):
        match self.type_:
            case "leaf":
                return self.value
            case "from":
                x, y = children_values[0]
                dx, dy = self.offset
                return (x+dx, y+dy)
            case "between":
                left, right = children_values
                return ((left[0] + right[0])//2, (left[1] + right[1])//2)


AT_PATTERN = r"^(?P<name>\w+) is at (?P<x>[+-]?\d+),(?P<y>[+-]?\d+)$"
FROM_PATTERN = r"^(?P<name>\w+) is (?P<dx>[+-]?\d+),(?P<dy>[+-]?\d+) from (?P<child1>\w+)$"
BETWEEN_PATTERN = r"^(?P<name>\w+) is between (?P<child1>\w+) and (?P<child2>\w+)$"

def parse_line(input: str) -> Node:
    if m:= re.fullmatch(AT_PATTERN, input):
        return Node(
            type_="leaf", 
            name=m["name"], 
            value=(int(m["x"]), int(m["y"]))
        )
    elif m:= re.fullmatch(FROM_PATTERN, input):
        return Node(
            type_="from", 
            name=m["name"], 
            offset=(int(m["dx"]), int(m["dy"])),
            children=[m["child1"]]
        )
    elif m:= re.fullmatch(BETWEEN_PATTERN, input):
        return Node(
            type_="between", 
            name=m["name"], 
            children=[m["child1"],m["child2"]]
        )
    else:
        raise ValueError("Could not parse " + input)


def build_graph(input_lines: list[str]) -> dict[str, Node]:
    graph = {}
    for line in input_lines:
        node = parse_line(line)
        graph[node.name] = node
    return graph


def find(target, graph, processed) -> str:
    to_process = deque([target])
    while (len(to_process) > 0):
        current = to_process[-1]
        if current in processed:
            # current node already processed in a previous run
            to_process.pop()
            continue
        node = graph[current]
        if node.type_ == "leaf":
            processed[current] = node.value
            to_process.pop()
        else:
            children_values = []
            all_processed = True
            for child in node.children:
                if child in processed:
                    children_values.append(processed[child])
                else:
                    to_process.append(child)
                    all_processed = False
            if all_processed:
                val = node.compute_value(children_values)
                processed[current] = val
                print("{} is at {}".format(current, processed[current]))
                to_process.pop()
            
    return processed[target]


# part 2 : equation system (Claude's idea)

def parse_part2(lines):
    eqs = []  # (coefs {var: coef}, cx, cy) : sum(coef*var) = c
    for l in lines:
        if m := re.fullmatch(r"(\w+) is at (-?\d+),(-?\d+)", l):
            eqs.append(({m[1]: 1}, int(m[2]), int(m[3])))
        elif m := re.fullmatch(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)", l):
            eqs.append(({m[1]: 1, m[4]: -1}, int(m[2]), int(m[3])))
        elif m := re.fullmatch(r"(\w+) is between (\w+) and (\w+)", l):
            c = defaultdict(int); c[m[1]] += 2; c[m[2]] -= 1; c[m[3]] -= 1
            eqs.append(({k: v for k, v in c.items() if v}, 0, 0))
    return eqs


def component(eqs, target):
    """ Find all variables tied to the target """
    by_var = defaultdict(list)
    for i, (c, _, _) in enumerate(eqs):
        for v in c: by_var[v].append(i)
    seen_v, seen_e, todo = {target}, set(), [target]
    while todo:
        for i in by_var[todo.pop()]:
            if i in seen_e: continue
            seen_e.add(i)
            for w in eqs[i][0]:
                if w not in seen_v: seen_v.add(w); todo.append(w)
    return [eqs[i] for i in sorted(seen_e)]


def solve(eqs, target):
    piv = {}  # var pivot -> (ligne, cx, cy), ligne[var] == 1, forme réduite
    for c, cx, cy in eqs:
        row, cx, cy = {k: F(v) for k, v in c.items()}, F(cx), F(cy)
        for v in [v for v in row if v in piv]:          # substituer les pivots connus
            k = row.pop(v, 0)
            if not k: continue
            prow, px, py = piv[v]
            for w, a in prow.items():
                if w == v: continue
                row[w] = row.get(w, 0) - k * a
                if not row[w]: del row[w]
            cx -= k * px; cy -= k * py
        if not row: continue                            # équation redondante
        p = target if target in row else next(iter(row))
        k = row[p]
        row = {w: a / k for w, a in row.items()}; cx /= k; cy /= k
        for v, (prow, px, py) in piv.items():           # éliminer p des autres lignes
            if p in prow:
                a = prow.pop(p)
                for w, b in row.items():
                    if w == p: continue
                    prow[w] = prow.get(w, 0) - a * b
                    if not prow[w]: del prow[w]
                piv[v] = (prow, px - a * cx, py - a * cy)
        piv[p] = (row, cx, cy)
    row, cx, cy = piv[target]
    assert row == {target: 1}, f"{target} pas déterminé : dépend de {row}"
    return cx, cy


if __name__ == '__main__':
    input = read_input(7)
    graph = build_graph(input)
    processed = {}
    part1 = find("SHOVEL", graph, processed)
    print("Part1 : ", part1)
    # part 2
    eqs = parse_part2(input)
    filtered = component(eqs, "X")
    part2 = solve(filtered, "X")
    print("Part 2:", part2)