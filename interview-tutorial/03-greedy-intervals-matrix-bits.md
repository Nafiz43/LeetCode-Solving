# Greedy, intervals, matrix and bits

[Back to the index](README.md)

## Greedy

<a id="maximum-subarray"></a>
### Maximum Subarray

The largest sum of a continuous stretch.

**Remember:** If your running total has gone negative, drop it and start fresh.

![Maximum Subarray, step by step](images/maximum-subarray.gif)

Medium · O(n) time, O(1) space · [LeetCode](https://leetcode.com/problems/maximum-subarray/) · [Code file](solutions/maximum-subarray.py)

<details><summary>Python solution</summary>

```python
def max_sub_array(nums):
    best, total = nums[0], 0
    for x in nums:
        total = max(total, 0) + x
        best = max(best, total)
    return best
```

</details>

<a id="jump-game"></a>
### Jump Game

Each number is your longest jump. Can you reach the end?

**Remember:** Walk backward and drag the goal post: if you can reach it from here, the goal is now here.

![Jump Game, step by step](images/jump-game.gif)

Medium · O(n) time, O(1) space · [LeetCode](https://leetcode.com/problems/jump-game/) · [Code file](solutions/jump-game.py)

<details><summary>Python solution</summary>

```python
def can_jump(nums):
    goal = len(nums) - 1
    for i in range(len(nums) - 2, -1, -1):
        if i + nums[i] >= goal:
            goal = i
    return goal == 0
```

</details>

## Intervals

<a id="insert-interval"></a>
### Insert Interval

Add one interval to a sorted list, merging overlaps.

**Remember:** Three groups: ends before me (keep), touches me (absorb), starts after me (keep).

![Insert Interval, step by step](images/insert-interval.gif)

Medium · O(n) time · [LeetCode](https://leetcode.com/problems/insert-interval/) · [Code file](solutions/insert-interval.py)

<details><summary>Python solution</summary>

```python
def insert(intervals, new):
    out = []
    for i, (s, e) in enumerate(intervals):
        if e < new[0]:
            out.append([s, e])
        elif s > new[1]:
            return out + [new] + intervals[i:]
        else:
            new = [min(s, new[0]), max(e, new[1])]
    return out + [new]
```

</details>

<a id="merge-intervals"></a>
### Merge Intervals · M

Combine every group of overlapping intervals.

**Remember:** Sort by start. Each one either stretches the last block or starts a new block.

![Merge Intervals, step by step](images/merge-intervals.gif)

Medium · O(n log n) time · [LeetCode](https://leetcode.com/problems/merge-intervals/) · [Code file](solutions/merge-intervals.py)

<details><summary>Python solution</summary>

```python
def merge(intervals):
    out = []
    for s, e in sorted(intervals):
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out
```

</details>

<a id="non-overlapping-intervals"></a>
### Non-overlapping Intervals

Fewest intervals to remove so none overlap.

**Remember:** Sort by end. Whoever finishes first leaves the most room, so keep them.

![Non-overlapping Intervals, step by step](images/non-overlapping-intervals.gif)

Medium · O(n log n) time · [LeetCode](https://leetcode.com/problems/non-overlapping-intervals/) · [Code file](solutions/non-overlapping-intervals.py)

<details><summary>Python solution</summary>

```python
def erase_overlap_intervals(intervals):
    removed, end = 0, float("-inf")
    for s, e in sorted(intervals, key=lambda x: x[1]):
        if s >= end:
            end = e
        else:
            removed += 1
    return removed
```

</details>

<a id="meeting-rooms"></a>
### Meeting Rooms

Can one person attend every meeting?

**Remember:** Sort by start. Trouble only comes from neighbors: does the next start before this one ends?

![Meeting Rooms, step by step](images/meeting-rooms.gif)

Easy · O(n log n) time · [LeetCode](https://leetcode.com/problems/meeting-rooms/) · [Code file](solutions/meeting-rooms.py)

<details><summary>Python solution</summary>

```python
def can_attend(meetings):
    meetings.sort()
    return all(a[1] <= b[0] for a, b in zip(meetings, meetings[1:]))
```

</details>

<a id="meeting-rooms-ii"></a>
### Meeting Rooms II

How many rooms are needed at once?

**Remember:** A door counter: +1 at each start, −1 at each end. The highest count is the answer.

![Meeting Rooms II, step by step](images/meeting-rooms-ii.gif)

Medium · O(n log n) time · [LeetCode](https://leetcode.com/problems/meeting-rooms-ii/) · [Code file](solutions/meeting-rooms-ii.py)

<details><summary>Python solution</summary>

```python
def min_meeting_rooms(meetings):
    events = sorted([(s, 1) for s, e in meetings] + [(e, -1) for s, e in meetings])
    rooms = best = 0
    for _, change in events:
        rooms += change
        best = max(best, rooms)
    return best
```

</details>

## Math & Geometry

<a id="rotate-image"></a>
### Rotate Image · M

Turn a square grid 90° clockwise, in place.

**Remember:** Flip over the diagonal, then mirror each row.

![Rotate Image, step by step](images/rotate-image.gif)

Medium · O(n²) time, O(1) space · [LeetCode](https://leetcode.com/problems/rotate-image/) · [Code file](solutions/rotate-image.py)

<details><summary>Python solution</summary>

```python
def rotate(m):
    n = len(m)
    for r in range(n):
        for c in range(r + 1, n):
            m[r][c], m[c][r] = m[c][r], m[r][c]
    for row in m:
        row.reverse()
    return m
```

</details>

<a id="spiral-matrix"></a>
### Spiral Matrix · M

Read the grid in a spiral.

**Remember:** Peel the top row, turn the rest a quarter turn, repeat. Or shrink four walls.

![Spiral Matrix, step by step](images/spiral-matrix.gif)

Medium · O(rows · cols) time · [LeetCode](https://leetcode.com/problems/spiral-matrix/) · [Code file](solutions/spiral-matrix.py)

<details><summary>Python solution</summary>

```python
def spiral_order(m):
    top, bottom, left, right = 0, len(m) - 1, 0, len(m[0]) - 1
    out = []
    while top <= bottom and left <= right:
        out += [m[top][c] for c in range(left, right + 1)]
        top += 1
        out += [m[r][right] for r in range(top, bottom + 1)]
        right -= 1
        if top <= bottom:
            out += [m[bottom][c] for c in range(right, left - 1, -1)]
            bottom -= 1
        if left <= right:
            out += [m[r][left] for r in range(bottom, top - 1, -1)]
            left += 1
    return out
```

</details>

<a id="set-matrix-zeroes"></a>
### Set Matrix Zeroes · M

If a cell is 0, clear its whole row and column.

**Remember:** Look first, write later: put sticky notes on the first row and column.

![Set Matrix Zeroes, step by step](images/set-matrix-zeroes.gif)

Medium · O(rows · cols) time, O(1) space · [LeetCode](https://leetcode.com/problems/set-matrix-zeroes/) · [Code file](solutions/set-matrix-zeroes.py)

<details><summary>Python solution</summary>

```python
def set_zeroes(m):
    R, C = len(m), len(m[0])
    first_col = any(m[r][0] == 0 for r in range(R))
    for r in range(R):
        for c in range(1, C):
            if m[r][c] == 0:
                m[r][0] = m[0][c] = 0
    for r in range(R - 1, -1, -1):
        for c in range(1, C):
            if m[r][0] == 0 or m[0][c] == 0:
                m[r][c] = 0
        if first_col:
            m[r][0] = 0
    return m
```

</details>

## Bit Manipulation

<a id="number-of-1-bits"></a>
### Number of 1 Bits

How many 1s are in the binary form?

**Remember:** n & (n − 1) erases the lowest 1. Count how many erasures until 0.

![Number of 1 Bits, step by step](images/number-of-1-bits.gif)

Easy · O(number of 1s) time · [LeetCode](https://leetcode.com/problems/number-of-1-bits/) · [Code file](solutions/number-of-1-bits.py)

<details><summary>Python solution</summary>

```python
def hamming_weight(n):
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count
```

</details>

<a id="counting-bits"></a>
### Counting Bits

Number of 1s for every value from 0 to n.

**Remember:** Chop off the last bit: i has the same 1s as i // 2, plus that last bit.

![Counting Bits, step by step](images/counting-bits.gif)

Easy · O(n) time · [LeetCode](https://leetcode.com/problems/counting-bits/) · [Code file](solutions/counting-bits.py)

<details><summary>Python solution</summary>

```python
def count_bits(n):
    bits = [0] * (n + 1)
    for i in range(1, n + 1):
        bits[i] = bits[i >> 1] + (i & 1)
    return bits
```

</details>

<a id="reverse-bits"></a>
### Reverse Bits

Mirror the 32 bits of a number.

**Remember:** Conveyor belt: take the last bit off n, push it onto the end of the result.

![Reverse Bits, step by step](images/reverse-bits.gif)

Easy · O(32) time · [LeetCode](https://leetcode.com/problems/reverse-bits/) · [Code file](solutions/reverse-bits.py)

<details><summary>Python solution</summary>

```python
def reverse_bits(n):
    out = 0
    for _ in range(32):
        out = (out << 1) | (n & 1)
        n >>= 1
    return out
```

</details>

<a id="missing-number"></a>
### Missing Number

0 to n with one number missing: which one?

**Remember:** XOR cancels twins. Mix all indexes with all values; only the missing one has no twin.

![Missing Number, step by step](images/missing-number.gif)

Easy · O(n) time, O(1) space · [LeetCode](https://leetcode.com/problems/missing-number/) · [Code file](solutions/missing-number.py)

<details><summary>Python solution</summary>

```python
def missing_number(nums):
    out = len(nums)
    for i, x in enumerate(nums):
        out ^= i ^ x
    return out
```

</details>

<a id="sum-of-two-integers"></a>
### Sum of Two Integers

Add two numbers without + or −.

**Remember:** XOR adds without carrying. AND finds the carries. Shift them left and repeat.

![Sum of Two Integers, step by step](images/sum-of-two-integers.gif)

Medium · O(32) time · [LeetCode](https://leetcode.com/problems/sum-of-two-integers/) · [Code file](solutions/sum-of-two-integers.py)

<details><summary>Python solution</summary>

```python
def get_sum(a, b):
    mask = 0xFFFFFFFF
    while b:
        a, b = (a ^ b) & mask, ((a & b) << 1) & mask
    return a if a < 0x80000000 else ~(a ^ mask)
```

</details>

