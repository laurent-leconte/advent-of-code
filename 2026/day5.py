from typing import Callable
from abc import abstractmethod
import re

APPEND_PATTERN = r"\[(\d)\]"
MULT_PATTERN = r"\*\[(\d)\]"
DIV_PATTERN = r"/\[(\d)\]"
REPLACE_PATTERN = r"/\[(\d)\]"
OCT_PATTERN = r"\[oct\]"
BSKP_PATTERN = r"\[bksp\]"

class Operation:
    @abstractmethod
    def exec(self, input:int) -> int:
        ...

class Append(Operation):
    def __init__(self, operand):
        self.operand = operand

    def exec(self, input):
        return input*10 + self.operand
    

class Multiply(Operation):
    def __init__(self, operand):
        self.operand = operand

    def exec(self, input):
        return input * self.operand

class Divide(Operation):
    def __init__(self, operand):
            self.operand = operand
    
    def exec(self, input):
        return input // self.operand

class Replace(Operation):
    def __init__(self, op1, op2):
        self.op1 = str(op1)
        self.op2 = str(op2)
        
    def exec(self, input):
        return int(str(input).replace(self.op1, self.op2))

class Octal(Operation):
    def exec(self, input):
        return int(oct(input)[2:])

class Backspace(Operation):
    def exec(self, input):
        return input // 10


regex_map = {
    APPEND_PATTERN: Append,
    MULT_PATTERN: Multiply,
    DIV_PATTERN: Divide,
    REPLACE_PATTERN: Replace,
    OCT_PATTERN: Octal,
    BSKP_PATTERN: Backspace
}

"""
def parse_instruction(input: str) -> list[Operation]:
    instructions = input.split(" ")
    operations = []
    for instruction in instructions:
        operation = None
        for regex, klass in regex_map:
            if m:= re.fullmatch(regex, instruction):
                if klass in (Octal, Backspace):
                    operation = klass()
                    break
                elif klass == Replace:
                    operation = klass(m)
"""

example = [
    Append(9),
    Multiply(9),
    Divide(2),
    Replace(1, 9),
    Octal(),
    Backspace()
]

puzzle = [
    Multiply(6),
    Append(4),
    Octal(),
    Append(7),
    Backspace(),
    Multiply(9),
    Replace(1, 9),
    Divide(2),
    Replace(0, 9)
]

def part1(operations: list[Operation]) -> int:
    current = set([0])
    all_numbers = set([0])
    for _ in range(3):
        next = set()
        for n in current:
            for op in operations:
                next.add(op.exec(n))
        all_numbers.update(next)
        current = next
    return sum(list(all_numbers))


def part2(operations: list[Operation]) -> int:
    all_numbers = set([0])
    found_last_round = set([0])
    round = 0
    while len(found_last_round) > 0:
        round += 1
        new_numbers = set()
        for n in found_last_round:
            for op in operations:
                m = op.exec(n)
                if m < 10000 and m not in all_numbers:
                    new_numbers.add(m)
        all_numbers.update(new_numbers)
        print("Round ", round, ": ", len(new_numbers))
        found_last_round = new_numbers
    return(sum(list(all_numbers)))
        

if __name__ == '__main__':
    print("Part 1:", part1(puzzle))
    print("Part 2:", part2(puzzle))