# Dynamic programming

[Back to the index](README.md)

## 1-D Dynamic Programming

<a id="climbing-stairs"></a>
### Climbing Stairs

Taking 1 or 2 steps at a time, how many ways to reach the top?

**Remember:** You arrive from one step below or two below: add those two numbers.

![Climbing Stairs, step by step](images/climbing-stairs.gif)

Easy · O(n) time, O(1) space · [LeetCode](https://leetcode.com/problems/climbing-stairs/) · [Code file](solutions/climbing-stairs.py)

<details><summary>Python solution</summary>

```python
def climb_stairs(n):
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b
```

</details>

<a id="house-robber"></a>
### House Robber

Take the most money without robbing two neighbors.

**Remember:** At each house: rob it (plus the best from two back) or skip it (keep the last best).

![House Robber, step by step](images/house-robber.gif)

Medium · O(n) time, O(1) space · [LeetCode](https://leetcode.com/problems/house-robber/) · [Code file](solutions/house-robber.py)

<details><summary>Python solution</summary>

```python
def rob(nums):
    two_back, last = 0, 0
    for x in nums:
        two_back, last = last, max(last, two_back + x)
    return last
```

</details>

<a id="house-robber-ii"></a>
### House Robber II

Same, but the houses form a circle.

**Remember:** First and last are neighbors, so solve it twice: without the last, then without the first.

![House Robber II, step by step](images/house-robber-ii.gif)

Medium · O(n) time, O(1) space · [LeetCode](https://leetcode.com/problems/house-robber-ii/) · [Code file](solutions/house-robber-ii.py)

<details><summary>Python solution</summary>

```python
def rob_circle(nums):
    def line(houses):
        two_back, last = 0, 0
        for x in houses:
            two_back, last = last, max(last, two_back + x)
        return last

    return max(nums[0], line(nums[:-1]), line(nums[1:]))
```

</details>

<a id="longest-palindromic-substring"></a>
### Longest Palindromic Substring

Find the longest stretch that reads the same both ways.

**Remember:** Drop a pebble at each center and let the ripple grow while both sides match.

![Longest Palindromic Substring, step by step](images/longest-palindromic-substring.gif)

Medium · O(n²) time, O(1) space · [LeetCode](https://leetcode.com/problems/longest-palindromic-substring/) · [Code file](solutions/longest-palindromic-substring.py)

<details><summary>Python solution</summary>

```python
def longest_palindrome(s):
    best = ""
    for i in range(len(s)):
        for l, r in ((i, i), (i, i + 1)):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l, r = l - 1, r + 1
            if r - l - 1 > len(best):
                best = s[l + 1 : r]
    return best
```

</details>

<a id="palindromic-substrings"></a>
### Palindromic Substrings

Count every stretch that is a palindrome.

**Remember:** Same ripples as before, but each successful ring counts as 1.

![Palindromic Substrings, step by step](images/palindromic-substrings.gif)

Medium · O(n²) time, O(1) space · [LeetCode](https://leetcode.com/problems/palindromic-substrings/) · [Code file](solutions/palindromic-substrings.py)

<details><summary>Python solution</summary>

```python
def count_substrings(s):
    count = 0
    for i in range(len(s)):
        for l, r in ((i, i), (i, i + 1)):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 1
                l, r = l - 1, r + 1
    return count
```

</details>

<a id="decode-ways"></a>
### Decode Ways

With A=1 … Z=26, how many ways can the digits be read?

**Remember:** Climbing Stairs with rules: a 1-step needs a digit 1–9, a 2-step needs 10–26.

![Decode Ways, step by step](images/decode-ways.gif)

Medium · O(n) time, O(1) space · [LeetCode](https://leetcode.com/problems/decode-ways/) · [Code file](solutions/decode-ways.py)

<details><summary>Python solution</summary>

```python
def num_decodings(s):
    two_back, last = 1, 1 if s[0] != "0" else 0
    for i in range(1, len(s)):
        now = 0
        if s[i] != "0":
            now += last
        if 10 <= int(s[i - 1 : i + 1]) <= 26:
            now += two_back
        two_back, last = last, now
    return last
```

</details>

<a id="coin-change"></a>
### Coin Change

Fewest coins that make the amount.

**Remember:** To pay a, put down one coin c, then look up the best answer for a − c.

![Coin Change, step by step](images/coin-change.gif)

Medium · O(amount · coins) time · [LeetCode](https://leetcode.com/problems/coin-change/) · [Code file](solutions/coin-change.py)

<details><summary>Python solution</summary>

```python
def coin_change(coins, amount):
    best = [0] + [float("inf")] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                best[a] = min(best[a], best[a - c] + 1)
    return best[amount] if best[amount] < float("inf") else -1
```

</details>

<a id="maximum-product-subarray"></a>
### Maximum Product Subarray

The largest product of a continuous stretch.

**Remember:** Carry both the biggest and the smallest: a negative number swaps them.

![Maximum Product Subarray, step by step](images/maximum-product-subarray.gif)

Medium · O(n) time, O(1) space · [LeetCode](https://leetcode.com/problems/maximum-product-subarray/) · [Code file](solutions/maximum-product-subarray.py)

<details><summary>Python solution</summary>

```python
def max_product(nums):
    hi = lo = best = nums[0]
    for x in nums[1:]:
        options = (x, hi * x, lo * x)
        hi, lo = max(options), min(options)
        best = max(best, hi)
    return best
```

</details>

<a id="word-break"></a>
### Word Break

Can the text be cut into dictionary words?

**Remember:** Stepping stones: position i is reachable if a word lands on it from a reachable stone.

![Word Break, step by step](images/word-break.gif)

Medium · O(n · total word length) time · [LeetCode](https://leetcode.com/problems/word-break/) · [Code file](solutions/word-break.py)

<details><summary>Python solution</summary>

```python
def word_break(s, words):
    ok = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        for w in words:
            if i >= len(w) and ok[i - len(w)] and s[i - len(w) : i] == w:
                ok[i] = True
                break
    return ok[-1]
```

</details>

<a id="longest-increasing-subsequence"></a>
### Longest Increasing Subsequence

Longest rising sequence, skipping numbers if needed.

**Remember:** Keep the smallest possible tail for each length. New number: extend, or lower a tail.

![Longest Increasing Subsequence, step by step](images/longest-increasing-subsequence.gif)

Medium · O(n log n) time · [LeetCode](https://leetcode.com/problems/longest-increasing-subsequence/) · [Code file](solutions/longest-increasing-subsequence.py)

<details><summary>Python solution</summary>

```python
from bisect import bisect_left

def length_of_lis(nums):
    tails = []
    for x in nums:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)
```

</details>

## 2-D Dynamic Programming

<a id="unique-paths"></a>
### Unique Paths

Moving only right or down, how many routes to the far corner?

**Remember:** Each cell = the one above + the one to the left.

![Unique Paths, step by step](images/unique-paths.gif)

Medium · O(rows · cols) time · [LeetCode](https://leetcode.com/problems/unique-paths/) · [Code file](solutions/unique-paths.py)

<details><summary>Python solution</summary>

```python
def unique_paths(m, n):
    row = [1] * n
    for _ in range(m - 1):
        for c in range(1, n):
            row[c] += row[c - 1]
    return row[-1]
```

</details>

<a id="longest-common-subsequence"></a>
### Longest Common Subsequence

Longest shared letter sequence, gaps allowed.

**Remember:** Match: step diagonally and add 1. No match: copy the better neighbor.

![Longest Common Subsequence, step by step](images/longest-common-subsequence.gif)

Medium · O(n · m) time · [LeetCode](https://leetcode.com/problems/longest-common-subsequence/) · [Code file](solutions/longest-common-subsequence.py)

<details><summary>Python solution</summary>

```python
def longest_common_subsequence(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[-1][-1]
```

</details>

