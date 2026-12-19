import random
import sys
from pathlib import Path


def write_case(
        out_dir: Path, name: str, nums: list[int], target:
        int
) -> None:
    path = out_dir / f"{name}.in"
    line2 = " ".join(map(str, nums))
    path.write_text(f"{len(nums)} {target}\n{line2}\n",
                    encoding="utf-8")


def make_unique_case(
        rng: random.Random, n: int, spread: int
) -> tuple[list[int], int]:
    evens: list[int] = []
    used: set[int] = set()
    while len(evens) < n - 1:
        val = rng.randint(-spread, spread) * 2
        if val not in used:
            used.add(val)
            evens.append(val)

    partner_val = evens[rng.randrange(len(evens))]
    target = rng.randint(-spread, spread) * 2 + 1
    odd_val = target - partner_val

    idx = rng.randrange(n)
    nums = evens[:idx] + [odd_val] + evens[idx:]
    return nums, target


def generate_all(out_dir: Path) -> int:
    out_dir.mkdir(parents=True, exist_ok=True)
    rng = random.Random(42)
    count = 0

    cases = [
        ("01_edge_min_n", [100, -100], 0),
        ("02_edge_duplicates", [7, 5, 12, 5, 99, 1],
         10),
        ("03_edge_bounds", [-10**9, 42, 10**9, 7, -3],
         0),
        ("04_edge_ends", [15, 2, 4, 6, 8, 10, 12, 14,
                          16, -20], -5),
    ]
    for name, nums, target in cases:
        write_case(out_dir, name, nums, target)
        count += 1

    for k, n in enumerate([50, 120, 250, 400, 500],
                          start=5):
        nums, target = make_unique_case(rng, n,
                                        100_000)
        write_case(out_dir, f"{k:02d}_med_random",
                   nums, target)
        count += 1

    n_max = 100_000
    evens = [i * 2 for i in range(n_max - 1)]
    target_10 = evens[-1] + 100_000_001
    nums_10 = evens + [target_10 - evens[-1]]
    write_case(out_dir, "10_stress_worst_case",
               nums_10, target_10)
    count += 1

    nums_11, target_11 = make_unique_case(rng, n_max,
                                          250_000_000)
    write_case(out_dir, "11_stress_random", nums_11,
               target_11)
    count += 1

    return count


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "tests"
    out = Path(arg)
    total = generate_all(out)
    print(f"Generated {total} test inputs in {out}")
