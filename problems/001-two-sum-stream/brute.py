import sys


def solve() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    target = int(data[1])
    nums = [int(x) for x in data[2 : 2 + n]]

    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                sys.stdout.write(f"{i} {j}\n")
                return


if __name__ == "__main__":
    solve()
