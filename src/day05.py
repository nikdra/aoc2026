from abc import ABC, abstractmethod

from aocd import get_data, submit


# Classes for Instructions so we have a uniform interface
# For part 2, the output is capped at 9999 (otherwise probably infinite solution space)
# for part 1, we never get close to the cap
class Instruction(ABC):
    @abstractmethod
    def __call__(self, x: int) -> int:
        pass

    def output_cap(self, output: int, x: int) -> int:
        return output if output <= 9999 else x

class AppendInstruction(Instruction):
    def __init__(self, value: int):
        self.value = value

    def __call__(self, x: int) -> int:
        return self.output_cap(x * 10 + self.value, x)

    def __str__(self) -> str:
        return f"[{self.value}]"
    
class MultiplyInstruction(Instruction):
    def __init__(self, value: int):
            self.value = value
    
    def __call__(self, x: int) -> int:
        return self.output_cap(x * self.value, x)

    def __str__(self) -> str:
        return f"[*{self.value}]"

class DivideInstruction(Instruction):
    def __init__(self, value: int):
            self.value = value
    
    def __call__(self, x: int) -> int:
        return  x // self.value # no output cap necessary

    def __str__(self) -> str:
        return f"[/{self.value}]"

class ReplaceInstruction(Instruction):
    def __init__(self, from_value: int, to_value: int):
            self.from_value = from_value
            self.to_value = to_value
    
    def __call__(self, x: int) -> int:
        # no output cap necessary (no digits are added)
        return int(str(x).replace(str(self.from_value), str(self.to_value)))

    def __str__(self) -> str:
        return f"[{self.from_value}->{self.to_value}]"

class OctalInstruction(Instruction):
    def __call__(self, x: int) -> int:
        return self.output_cap(int(oct(x)[2:]), x)

    def __str__(self) -> str:
        return "[oct]"

class BackSpaceInstruction(Instruction):
    def __call__(self, x: int) -> int:
        return x // 10 # no output cap necessary

    def __str__(self) -> str:
        return "[bksp]"
        

# parse the data into classes that represent instructions
def parse_data(data:str) -> list[Instruction]:
    ret: list[Instruction] = []
    for item in data.split():
        instruction = item.strip("[]")
        if len(instruction) == 1:
            ret.append(AppendInstruction(int(instruction)))
        elif instruction.startswith("*"):
            ret.append(MultiplyInstruction(int(instruction[1:])))
        elif instruction.startswith('/'):
            ret.append(DivideInstruction(int(instruction[1:])))
        elif instruction == 'oct':
            ret.append(OctalInstruction())
        elif instruction == 'bksp':
            ret.append(BackSpaceInstruction())
        elif "->" in instruction:
            a, b = instruction.split('->')
            ret.append(ReplaceInstruction(int(a), int(b)))
        else:
            raise ValueError(f"Unknown Instruction: {instruction}")
    return ret

# a standard exhaustive bfs with cycles
# numbers are nodes, instructions are edges
# we start with zero presses
def bfs(data: list[Instruction], rounds: int | None = None) -> int:
    total: set[int] = {0}
    curr: set[int] = {0}
    round = 0
    while curr:
        frontier: set[int] = set()
        for c in curr:
            for inst in data:
                nxt = inst(c)
                if nxt not in total:
                    frontier.add(nxt)
        total |= frontier
        curr = frontier
        round += 1
        if rounds is not None and round == rounds:
            # early break for part 1: at most three button presses
            return sum(total)
    return sum(total)

def part1(data: list[Instruction]) -> int:
    return bfs(data, 3)

def part2(data: list[Instruction]) -> int:
    # when you realize that you did not have to mess around with permutations and could have done a bfs from the start
    # you live and you learn
    return bfs(data)

if __name__ == "__main__":
    data = get_data(day=5, year=2026)
    submit(part1(parse_data(data)), part="a", day=5, year=2026)
    submit(part2(parse_data(data)), part="b", day=5, year=2026)