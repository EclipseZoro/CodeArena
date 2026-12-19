import sys


def solve() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    target = int(data[1])
    nums = [int(x) for x in data[2 : 2 + n]]

    seen: dict[int, int] = {}
    for j, val in enumerate(nums):
        need = target - val
        if need in seen:
            sys.stdout.write(f"{seen[need]} {j}\n")
            return
        seen[val] = j


if __name__ == "__main__":
    solve()
