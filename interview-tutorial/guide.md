# Guide to a 70-minute coding screen

[Back to the index](README.md)

Many companies use CodeSignal's General Coding format: 4 questions in 70 minutes. This guide is for practice beforehand. During a real test, follow its rules and don't open these notes.

## The four questions

| Question | Tests | Typical code | CodeSignal's average time | Target time |
| --- | --- | --- | --- | --- |
| 1. Basic coding | Array and string loops | 5–10 lines | 10 min | 6 min |
| 2. Data manipulation | Digits, string splitting, array edits | 10–20 lines | 15 min | 10 min |
| 3. Implementation | 2D grids, simulation, hashmaps | 25–40 lines | 20 min | 22 min |
| 4. Problem solving | Hashmaps, two pointers, greedy, basic discrete math | 25–35 lines | 30 min | 24 min |

The averages add up to 75 minutes, so time is the real limit. The framework leaves graphs and dynamic programming out of question 3, and specialized algorithms such as Dijkstra out of question 4. Source: [CodeSignal's framework brief](https://discover.codesignal.com/rs/659-AFH-023/images/General-Coding-Skills-Evaluation-Framework-CodeSignal-Skills-Evaluation-Lab-Short.pdf).

## Pacing

1. **Minutes 0–2:** read all four questions.
2. **Minutes 2–18:** finish questions 1 and 2, and submit each.
3. **Minutes 18–64:** do questions 3 and 4. Start with whichever you can already see how to solve.
4. **Minutes 64–70:** recheck empty input, one element, duplicates and negatives.

Submit before leaving a question. If you make no progress for 8 minutes, switch. A slow answer that passes some tests beats a blank one.

## Which tool to reach for

| When the question says | Reach for | Cost |
| --- | --- | --- |
| Count pairs with a sum or difference | Hashmap of values seen so far | O(n) |
| Subarrays with sum k | Prefix sums plus a hashmap | O(n) |
| Longest stretch where a condition holds | Sliding window | O(n) |
| Sorted input, find a pair | Two pointers | O(n) |
| Rotate, tilt or drop in a grid | Transpose, then handle rows | O(rows × cols) |
| Fewest steps in a grid | Breadth-first search | O(rows × cols) |
| Overlapping ranges | Sort by start, then merge | O(n log n) |
| Repeatedly take the smallest | `heapq` | O(log n) each |

### Subarrays with sum k

```python
from collections import Counter

def subarrays_with_sum(nums, k):
    seen, prefix, total = Counter({0: 1}), 0, 0
    for x in nums:
        prefix += x
        total += seen[prefix - k]
        seen[prefix] += 1
    return total
```

### Grid moves

```python
clockwise = [list(r) for r in zip(*g[::-1])]
transposed = [list(r) for r in zip(*g)]
mirrored = [r[::-1] for r in g]
```

The other templates are worked problems: [sliding window](02-arrays-windows-search.md#longest-substring-without-repeating-characters), [grid search](07-live-interview.md#shortest-path-in-a-grid) and [merging intervals](03-greedy-intervals-matrix-bits.md#merge-intervals).

### Python traps

- `[[0] * c] * r` repeats one row r times. Use `[[0] * c for _ in range(r)]`.
- `list.pop(0)` and `x in some_list` are O(n). Use `deque` and `set`.
- Building a string with `+=` in a long loop is slow. Append to a list, then `"".join`.
- `-7 // 2` is -4, but `int(-7 / 2)` is -3.

## Timed mock: 70 minutes

1. **Peak days.** Count the days strictly hotter than every neighboring day. The first and last days have one neighbor. `[3, 5, 2, 2, 7]` → `2`
2. **Reversed wins.** Reverse the digits of each number, dropping leading zeros. Count positions where the result is greater than the next original number. `[12, 20, 31, 5]` → `2`
3. **Tilting warehouse.** A grid holds boxes `B`, fixed walls `#` and empty cells `.`. `L` and `R` slide every box left or right until something stops it. `T` rotates the whole grid 90° clockwise. `["B.#B.", "..B.."]` with `"RT"` → `["..", ".B", ".#", "..", "BB"]`
4. **Distant pairs.** Count pairs i < j where `nums[i] + nums[j]` is divisible by k and j − i ≥ d. There can be 100,000 numbers. `[1, 5, 3, 3, 1]`, k = 6, d = 2 → `1`

<details><summary>Solutions (finish the mock first)</summary>

```python
from collections import defaultdict

def warm_days(t):
    n, count = len(t), 0
    for i in range(n):
        left = i == 0 or t[i] > t[i - 1]
        right = i == n - 1 or t[i] > t[i + 1]
        if left and right:
            count += 1
    return count

def reversed_wins(nums):
    return sum(int(str(a)[::-1]) > b for a, b in zip(nums, nums[1:]))

def run(grid, commands):
    def tilt_right(row):
        parts = "".join(row).split("#")
        packed = ["." * p.count(".") + "B" * p.count("B") for p in parts]
        return list("#".join(packed))

    g = [list(r) for r in grid]
    for c in commands:
        if c == "R":
            g = [tilt_right(r) for r in g]
        elif c == "L":
            g = [tilt_right(r[::-1])[::-1] for r in g]
        else:
            g = [list(r) for r in zip(*g[::-1])]
    return ["".join(r) for r in g]

def far_pairs(nums, k, d):
    seen, total = defaultdict(int), 0
    for j, x in enumerate(nums):
        if j - d >= 0:
            seen[nums[j - d] % k] += 1
        total += seen[-x % k]
    return total
```

</details>
