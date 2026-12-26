# Screen practice

[Back to the index](README.md)

16 original problems, grouped by the slot they resemble in a 4-question, 70-minute coding screen.

## Screen practice: question 1 style

<a id="low-battery-alerts"></a>
### Low Battery Alerts · M

A phone logs its battery level. Count how many times it drops from 20 or more to below 20.

**Remember:** Compare each value with the one before it. An alert is a crossing, not a low value.

![Low Battery Alerts, step by step](images/low-battery-alerts.gif)

Easy · O(n) time, O(1) space · [Code file](solutions/low-battery-alerts.py)

<details><summary>Python solution</summary>

```python
def low_battery_alerts(levels):
    alerts = 0
    for before, now in zip(levels, levels[1:]):
        if before >= 20 and now < 20:
            alerts += 1
    return alerts
```

</details>

<a id="widest-digit-gap"></a>
### Widest Digit Gap · M

For each number, take its largest digit minus its smallest. Return the number with the biggest gap (first one wins ties).

**Remember:** Turn the number into text and every digit becomes easy to reach. Use > (not ≥) to keep the first winner.

![Widest Digit Gap, step by step](images/widest-digit-gap.gif)

Easy · O(total digits) time · [Code file](solutions/widest-digit-gap.py)

<details><summary>Python solution</summary>

```python
def widest_digit_gap(nums):
    best, best_gap = None, -1
    for x in nums:
        digits = [int(ch) for ch in str(x)]
        gap = max(digits) - min(digits)
        if gap > best_gap:
            best, best_gap = x, gap
    return best
```

</details>

## Screen practice: question 2 style

<a id="squeeze-the-log"></a>
### Squeeze the Log · M

Shorten repeated letters: 'aaabccdd' becomes 'a3bc2d2'. A single letter gets no number.

**Remember:** Run a finger to the end of each streak, write it down, then jump there.

![Squeeze the Log, step by step](images/squeeze-the-log.gif)

Easy · O(n) time · [Similar on LeetCode: String Compression](https://leetcode.com/problems/string-compression/) · [Code file](solutions/squeeze-the-log.py)

<details><summary>Python solution</summary>

```python
def squeeze(s):
    out, i = [], 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out.append(s[i] + (str(j - i) if j - i > 1 else ""))
        i = j
    return "".join(out)
```

</details>

<a id="minutes-watched"></a>
### Minutes Watched · M

Sessions look like '09:50-10:15'. Add up the minutes. A session may run past midnight.

**Remember:** Turn every clock time into minutes since midnight. Then % 1440 fixes midnight for free.

![Minutes Watched, step by step](images/minutes-watched.gif)

Medium · O(n) time · [Code file](solutions/minutes-watched.py)

<details><summary>Python solution</summary>

```python
def minutes_watched(sessions):
    def minutes(t):
        h, m = t.split(":")
        return int(h) * 60 + int(m)

    total = 0
    for s in sessions:
        start, end = s.split("-")
        total += (minutes(end) - minutes(start)) % 1440
    return total
```

</details>

<a id="newer-app-version"></a>
### Newer App Version · M

Which version is newer: '2.10.1' or '2.9'? Missing parts count as 0.

**Remember:** Split on dots and compare as numbers. As text, '10' looks smaller than '9'.

![Newer App Version, step by step](images/newer-app-version.gif)

Medium · O(length) time · [Similar on LeetCode: Compare Version Numbers](https://leetcode.com/problems/compare-version-numbers/) · [Code file](solutions/newer-app-version.py)

<details><summary>Python solution</summary>

```python
def newer(a, b):
    x = [int(p) for p in a.split(".")]
    y = [int(p) for p in b.split(".")]
    size = max(len(x), len(y))
    x += [0] * (size - len(x))
    y += [0] * (size - len(y))
    if x == y:
        return "same"
    return a if x > y else b
```

</details>

## Screen practice: question 3 style

<a id="clear-full-rows"></a>
### Clear Full Rows · M

Remove every completely filled row. The rows above fall down, and empty rows fill the top.

**Remember:** Don't move cells. Keep the rows that survive, then stack empty rows on top.

![Clear Full Rows, step by step](images/clear-full-rows.gif)

Medium · O(rows · cols) time · [Code file](solutions/clear-full-rows.py)

<details><summary>Python solution</summary>

```python
def clear_full_rows(grid):
    cols = len(grid[0])
    keep = [row for row in grid if "." in row]
    cleared = len(grid) - len(keep)
    return ["." * cols] * cleared + keep
```

</details>

<a id="patrol-robot"></a>
### Patrol Robot · M

A robot starts at the top-left facing right. It turns right when blocked. How many different cells does it visit before it repeats itself?

**Remember:** Keep four directions in a list. Turning right is (d + 1) % 4. Stop when the same cell AND direction come back.

![Patrol Robot, step by step](images/patrol-robot.gif)

Medium · O(rows · cols) time · [Similar on LeetCode: Walking Robot Simulation](https://leetcode.com/problems/walking-robot-simulation/) · [Code file](solutions/patrol-robot.py)

<details><summary>Python solution</summary>

```python
def patrol(grid):
    R, C = len(grid), len(grid[0])
    steps = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    r = c = d = 0
    states, cells = set(), set()
    while (r, c, d) not in states:
        states.add((r, c, d))
        cells.add((r, c))
        nr, nc = r + steps[d][0], c + steps[d][1]
        if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == ".":
            r, c = nr, nc
        else:
            d = (d + 1) % 4
    return len(cells)
```

</details>

<a id="turn-the-outer-ring"></a>
### Turn the Outer Ring · M

Rotate only the border of a grid clockwise by k steps. The inside stays still.

**Remember:** Unroll, shift, roll back: copy the ring into a list, slide it, then write it back.

![Turn the Outer Ring, step by step](images/turn-the-outer-ring.gif)

Medium · O(rows + cols) time · [Similar on LeetCode: Cyclically Rotating a Grid](https://leetcode.com/problems/cyclically-rotating-a-grid/) · [Code file](solutions/turn-the-outer-ring.py)

<details><summary>Python solution</summary>

```python
def turn_ring(grid, k):
    R, C = len(grid), len(grid[0])
    ring = ([(0, c) for c in range(C)]
            + [(r, C - 1) for r in range(1, R)]
            + [(R - 1, c) for c in range(C - 2, -1, -1)]
            + [(r, 0) for r in range(R - 2, 0, -1)])
    values = [grid[r][c] for r, c in ring]
    n = len(ring)
    for i, (r, c) in enumerate(ring):
        grid[r][c] = values[(i - k) % n]
    return grid
```

</details>

<a id="strongest-diagonal"></a>
### Strongest Diagonal · M

Which down-right diagonal has the largest sum?

**Remember:** Cells on the same diagonal share the same r − c. Use it as a hashmap key.

![Strongest Diagonal, step by step](images/strongest-diagonal.gif)

Medium · O(rows · cols) time · [Similar on LeetCode: Sort the Matrix Diagonally](https://leetcode.com/problems/sort-the-matrix-diagonally/) · [Code file](solutions/strongest-diagonal.py)

<details><summary>Python solution</summary>

```python
def strongest_diagonal(grid):
    sums = defaultdict(int)
    for r, row in enumerate(grid):
        for c, x in enumerate(row):
            sums[r - c] += x
    return max(sums.values())
```

</details>

<a id="wrap-and-right-align"></a>
### Wrap and Right-Align · M

Fit words into lines of a fixed width, then push each line to the right with spaces.

**Remember:** Pack greedily: will the next word plus one space still fit? If not, close the line.

![Wrap and Right-Align, step by step](images/wrap-and-right-align.gif)

Medium · O(total characters) time · [Similar on LeetCode: Text Justification](https://leetcode.com/problems/text-justification/) · [Code file](solutions/wrap-and-right-align.py)

<details><summary>Python solution</summary>

```python
def wrap_right(words, width):
    lines, line = [], ""
    for w in words:
        trial = w if not line else line + " " + w
        if len(trial) <= width:
            line = trial
        else:
            lines.append(line.rjust(width))
            line = w
    if line:
        lines.append(line.rjust(width))
    return lines
```

</details>

## Screen practice: question 4 style

<a id="longest-balanced-stretch"></a>
### Longest Balanced Stretch · M

In a string of L and R, find the longest stretch with equally many of each.

**Remember:** L is +1, R is −1. When the running total returns to an old value, everything in between is balanced.

![Longest Balanced Stretch, step by step](images/longest-balanced-stretch.gif)

Medium · O(n) time, O(n) space · [Similar on LeetCode: Contiguous Array](https://leetcode.com/problems/contiguous-array/) · [Code file](solutions/longest-balanced-stretch.py)

<details><summary>Python solution</summary>

```python
def longest_balanced(s):
    first, total, best = {0: -1}, 0, 0
    for i, ch in enumerate(s):
        total += 1 if ch == "L" else -1
        if total in first:
            best = max(best, i - first[total])
        else:
            first[total] = i
    return best
```

</details>

<a id="full-boxes"></a>
### Full Boxes · M

Boxes hold k items. Count the continuous runs of orders whose total fills boxes exactly (divisible by k).

**Remember:** If two running totals leave the same remainder, the part between them divides evenly.

![Full Boxes, step by step](images/full-boxes.gif)

Medium · O(n) time, O(k) space · [Similar on LeetCode: Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) · [Code file](solutions/full-boxes.py)

<details><summary>Python solution</summary>

```python
def full_boxes(orders, k):
    seen, total, count = Counter({0: 1}), 0, 0
    for x in orders:
        total = (total + x) % k
        count += seen[total]
        seen[total] += 1
    return count
```

</details>

<a id="in-step-pairs"></a>
### In-Step Pairs · M

Count pairs i < j where the values differ by exactly as much as the positions: a[j] − a[i] = j − i.

**Remember:** Move each index to its own side: a[j] − j = a[i] − i. Now it is just counting equal numbers.

![In-Step Pairs, step by step](images/in-step-pairs.gif)

Medium · O(n) time, O(n) space · [Similar on LeetCode: Count Number of Bad Pairs](https://leetcode.com/problems/count-number-of-bad-pairs/) · [Code file](solutions/in-step-pairs.py)

<details><summary>Python solution</summary>

```python
def in_step_pairs(a):
    seen, count = Counter(), 0
    for i, x in enumerate(a):
        count += seen[x - i]
        seen[x - i] += 1
    return count
```

</details>

<a id="next-louder-song"></a>
### Next Louder Song · M

For each song, how many songs until a louder one plays? 0 if none.

**Remember:** A waiting line of songs with no answer yet. A loud song answers every quieter one at the end of the line.

![Next Louder Song, step by step](images/next-louder-song.gif)

Medium · O(n) time, O(n) space · [Similar on LeetCode: Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) · [Code file](solutions/next-louder-song.py)

<details><summary>Python solution</summary>

```python
def next_louder(volume):
    out, waiting = [0] * len(volume), []
    for i, v in enumerate(volume):
        while waiting and volume[waiting[-1]] < v:
            j = waiting.pop()
            out[j] = i - j
        waiting.append(i)
    return out
```

</details>

<a id="third-highest-score-live"></a>
### Third-Highest Score, Live · M

Scores arrive one at a time. After each, report the k-th highest so far.

**Remember:** Keep a VIP room with k seats. The lowest person in the room is the k-th highest.

![Third-Highest Score, Live, step by step](images/third-highest-score-live.gif)

Medium · O(n log k) time, O(k) space · [Similar on LeetCode: Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) · [Code file](solutions/third-highest-score-live.py)

<details><summary>Python solution</summary>

```python
def kth_highest_live(scores, k):
    heap, out = [], []
    for x in scores:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
        out.append(heap[0] if len(heap) == k else None)
    return out
```

</details>

<a id="two-channel-binge"></a>
### Two-Channel Binge · M

Longest stretch of videos that uses at most two different channels.

**Remember:** Stretch right. When a third channel appears, squeeze left until one channel is gone.

![Two-Channel Binge, step by step](images/two-channel-binge.gif)

Medium · O(n) time · [Similar on LeetCode: Fruit Into Baskets](https://leetcode.com/problems/fruit-into-baskets/) · [Code file](solutions/two-channel-binge.py)

<details><summary>Python solution</summary>

```python
def two_channel_binge(videos):
    count, l, best = Counter(), 0, 0
    for r, ch in enumerate(videos):
        count[ch] += 1
        while len(count) > 2:
            count[videos[l]] -= 1
            if count[videos[l]] == 0:
                del count[videos[l]]
            l += 1
        best = max(best, r - l + 1)
    return best
```

</details>

