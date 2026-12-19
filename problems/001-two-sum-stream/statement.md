# Two-Sum Stream
    You are processing a sequence of `n` integer telemetry
    readings `a[0], a[1], ..., a[n - 1]` captured from a live
    match server, along with a target checksum `target`.

    Find the unique pair of distinct positions `(i, j)` with `0
    <= i < j < n` such that:

    `a[i] + a[j] == target`

    It is guaranteed that **exactly one** valid pair exists for
    every test case.

## Input Format

    - The first line contains two space-separated integers `n`
    and `target`.
    - The second line contains `n` space-separated integers
    `a[0] a[1] ... a[n - 1]`.

## Output Format

    - Print two space-separated integers `i` and `j` (`0 <= i <
    j < n`) on a single line.

## Constraints

    - `2 <= n <= 100000`
    - `-10^9 <= a[k] <= 10^9`
    - `-2 * 10^9 <= target <= 2 * 10^9`
    - Exactly one valid pair `(i, j)` exists.

## Examples

### Example 1

**Input**
```text
4 9
2 7 11 15
```

Output

    0 1

Explanation: a[0] + a[1] = 2 + 7 = 9.

Example 2

Input

    5 -3
    -8 4 5 -1 12

Output

    0 2

Explanation: a[0] + a[2] = -8 + 5 = -3.