# Arrays, windows and search

[Back to the index](README.md)

## Arrays & Hashing

<a id="contains-duplicate"></a>
### Contains Duplicate

Does any number appear twice?

**Remember:** Guest list at the door: if the name is already on it, you found a repeat.

![Contains Duplicate, step by step](images/contains-duplicate.gif)

Easy · O(n) time, O(n) space · [LeetCode](https://leetcode.com/problems/contains-duplicate/) · [Code file](solutions/contains-duplicate.py)

<details><summary>Python solution</summary>

```python
def contains_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False
```

</details>

<a id="valid-anagram"></a>
### Valid Anagram

Do two words use exactly the same letters?

**Remember:** A balance scale: s adds a weight, t removes it. All zeros means balanced.

![Valid Anagram, step by step](images/valid-anagram.gif)

Easy · O(n) time, O(1) space for a fixed alphabet · [LeetCode](https://leetcode.com/problems/valid-anagram/) · [Code file](solutions/valid-anagram.py)

<details><summary>Python solution</summary>

```python
def is_anagram(s, t):
    if len(s) != len(t):
        return False
    count = defaultdict(int)
    for a, b in zip(s, t):
        count[a] += 1
        count[b] -= 1
    return all(v == 0 for v in count.values())
```

</details>

<a id="two-sum"></a>
### Two Sum · M

Find the two positions whose numbers add up to the target.

**Remember:** Each number asks the map: is my missing half already here?

![Two Sum, step by step](images/two-sum.gif)

Easy · O(n) time, O(n) space · [LeetCode](https://leetcode.com/problems/two-sum/) · [Code file](solutions/two-sum.py)

<details><summary>Python solution</summary>

```python
def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
```

</details>

<a id="group-anagrams"></a>
### Group Anagrams · M

Put words made of the same letters into the same group.

**Remember:** Sort the letters: anagrams all get the same name tag.

![Group Anagrams, step by step](images/group-anagrams.gif)

Medium · O(n · k log k) time for n words of length k · [LeetCode](https://leetcode.com/problems/group-anagrams/) · [Code file](solutions/group-anagrams.py)

<details><summary>Python solution</summary>

```python
def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        groups["".join(sorted(w))].append(w)
    return list(groups.values())
```

</details>

<a id="top-k-frequent-elements"></a>
### Top K Frequent Elements

Return the k numbers that appear most often.

**Remember:** Shelves numbered by count: file each number on its shelf, then read from the top shelf down.

![Top K Frequent Elements, step by step](images/top-k-frequent-elements.gif)

Medium · O(n) time, O(n) space · [LeetCode](https://leetcode.com/problems/top-k-frequent-elements/) · [Code file](solutions/top-k-frequent-elements.py)

<details><summary>Python solution</summary>

```python
def top_k_frequent(nums, k):
    count = Counter(nums)
    shelves = [[] for _ in range(len(nums) + 1)]
    for x, c in count.items():
        shelves[c].append(x)
    out = []
    for c in range(len(nums), 0, -1):
        for x in shelves[c]:
            out.append(x)
            if len(out) == k:
                return out
```

</details>

<a id="encode-and-decode-strings"></a>
### Encode and Decode Strings · M

Turn a list of strings into one string and back again.

**Remember:** Like a parcel label: write the length, then #, then the contents.

![Encode and Decode Strings, step by step](images/encode-and-decode-strings.gif)

Medium · O(total characters) time · [LeetCode](https://leetcode.com/problems/encode-and-decode-strings/) · [Code file](solutions/encode-and-decode-strings.py)

<details><summary>Python solution</summary>

```python
def encode(words):
    return "".join(f"{len(w)}#{w}" for w in words)

def decode(s):
    out, i = [], 0
    while i < len(s):
        j = s.index("#", i)
        n = int(s[i:j])
        out.append(s[j + 1 : j + 1 + n])
        i = j + 1 + n
    return out
```

</details>

<a id="product-of-array-except-self"></a>
### Product of Array Except Self · M

For each position, multiply every other number, without dividing.

**Remember:** Two sweeps: carry the left product rightward, then the right product leftward.

![Product of Array Except Self, step by step](images/product-of-array-except-self.gif)

Medium · O(n) time, O(1) extra space · [LeetCode](https://leetcode.com/problems/product-of-array-except-self/) · [Code file](solutions/product-of-array-except-self.py)

<details><summary>Python solution</summary>

```python
def product_except_self(nums):
    out = [1] * len(nums)
    left = 1
    for i in range(len(nums)):
        out[i] = left
        left *= nums[i]
    right = 1
    for i in range(len(nums) - 1, -1, -1):
        out[i] *= right
        right *= nums[i]
    return out
```

</details>

<a id="longest-consecutive-sequence"></a>
### Longest Consecutive Sequence · M

Length of the longest run like 1, 2, 3, 4, in any order.

**Remember:** Only start counting at a number with no left neighbor.

![Longest Consecutive Sequence, step by step](images/longest-consecutive-sequence.gif)

Medium · O(n) time, O(n) space · [LeetCode](https://leetcode.com/problems/longest-consecutive-sequence/) · [Code file](solutions/longest-consecutive-sequence.py)

<details><summary>Python solution</summary>

```python
def longest_consecutive(nums):
    s, best = set(nums), 0
    for x in s:
        if x - 1 not in s:
            n = 1
            while x + n in s:
                n += 1
            best = max(best, n)
    return best
```

</details>

## Two Pointers

<a id="valid-palindrome"></a>
### Valid Palindrome · M

Does the text read the same both ways, ignoring punctuation and case?

**Remember:** Two people walk in from both ends and compare letters.

![Valid Palindrome, step by step](images/valid-palindrome.gif)

Easy · O(n) time, O(1) space · [LeetCode](https://leetcode.com/problems/valid-palindrome/) · [Code file](solutions/valid-palindrome.py)

<details><summary>Python solution</summary>

```python
def is_palindrome(s):
    l, r = 0, len(s) - 1
    while l < r:
        if not s[l].isalnum():
            l += 1
        elif not s[r].isalnum():
            r -= 1
        elif s[l].lower() != s[r].lower():
            return False
        else:
            l, r = l + 1, r - 1
    return True
```

</details>

<a id="3sum"></a>
### 3Sum

Find all unique triples that add up to 0.

**Remember:** Fix one number, then squeeze the rest from both sides.

![3Sum, step by step](images/3sum.gif)

Medium · O(n²) time · [LeetCode](https://leetcode.com/problems/3sum/) · [Code file](solutions/3sum.py)

<details><summary>Python solution</summary>

```python
def three_sum(nums):
    nums.sort()
    out = []
    for i in range(len(nums) - 2):
        if i and nums[i] == nums[i - 1]:
            continue
        l, r = i + 1, len(nums) - 1
        while l < r:
            total = nums[i] + nums[l] + nums[r]
            if total < 0:
                l += 1
            elif total > 0:
                r -= 1
            else:
                out.append([nums[i], nums[l], nums[r]])
                l += 1
                while l < r and nums[l] == nums[l - 1]:
                    l += 1
    return out
```

</details>

<a id="container-with-most-water"></a>
### Container With Most Water

Pick two walls that hold the most water.

**Remember:** Start widest. Only the shorter wall can improve, so move that one.

![Container With Most Water, step by step](images/container-with-most-water.gif)

Medium · O(n) time, O(1) space · [LeetCode](https://leetcode.com/problems/container-with-most-water/) · [Code file](solutions/container-with-most-water.py)

<details><summary>Python solution</summary>

```python
def max_area(h):
    l, r, best = 0, len(h) - 1, 0
    while l < r:
        best = max(best, (r - l) * min(h[l], h[r]))
        if h[l] < h[r]:
            l += 1
        else:
            r -= 1
    return best
```

</details>

## Sliding Window

<a id="best-time-to-buy-and-sell-stock"></a>
### Best Time to Buy and Sell Stock

Buy once, sell later: what is the biggest profit?

**Remember:** Remember the cheapest day so far and ask: what if I sold today?

![Best Time to Buy and Sell Stock, step by step](images/best-time-to-buy-and-sell-stock.gif)

Easy · O(n) time, O(1) space · [LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) · [Code file](solutions/best-time-to-buy-and-sell-stock.py)

<details><summary>Python solution</summary>

```python
def max_profit(prices):
    low, best = prices[0], 0
    for p in prices:
        low = min(low, p)
        best = max(best, p - low)
    return best
```

</details>

<a id="longest-substring-without-repeating-characters"></a>
### Longest Substring Without Repeating Characters · M

Length of the longest stretch with no repeated letter.

**Remember:** A stretchy window: when a letter repeats, jump the left edge past its old copy.

![Longest Substring Without Repeating Characters, step by step](images/longest-substring-without-repeating-characters.gif)

Medium · O(n) time · [LeetCode](https://leetcode.com/problems/longest-substring-without-repeating-characters/) · [Code file](solutions/longest-substring-without-repeating-characters.py)

<details><summary>Python solution</summary>

```python
def length_of_longest_substring(s):
    last, l, best = {}, 0, 0
    for r, ch in enumerate(s):
        if last.get(ch, -1) >= l:
            l = last[ch] + 1
        last[ch] = r
        best = max(best, r - l + 1)
    return best
```

</details>

<a id="longest-repeating-character-replacement"></a>
### Longest Repeating Character Replacement

Change at most k letters: how long can one repeated letter run?

**Remember:** Window length minus its most common letter = letters to repaint. Keep that ≤ k.

![Longest Repeating Character Replacement, step by step](images/longest-repeating-character-replacement.gif)

Medium · O(n) time · [LeetCode](https://leetcode.com/problems/longest-repeating-character-replacement/) · [Code file](solutions/longest-repeating-character-replacement.py)

<details><summary>Python solution</summary>

```python
def character_replacement(s, k):
    count, l, top = defaultdict(int), 0, 0
    for r, ch in enumerate(s):
        count[ch] += 1
        top = max(top, count[ch])
        if (r - l + 1) - top > k:
            count[s[l]] -= 1
            l += 1
    return len(s) - l
```

</details>

<a id="minimum-window-substring"></a>
### Minimum Window Substring

Shortest stretch of s containing every letter of t.

**Remember:** Stretch right until it has everything, then squeeze from the left until it breaks.

![Minimum Window Substring, step by step](images/minimum-window-substring.gif)

Hard · O(n + m) time · [LeetCode](https://leetcode.com/problems/minimum-window-substring/) · [Code file](solutions/minimum-window-substring.py)

<details><summary>Python solution</summary>

```python
def min_window(s, t):
    need, missing = Counter(t), len(t)
    l, best = 0, ""
    for r, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1
        while missing == 0:
            if not best or r - l + 1 < len(best):
                best = s[l : r + 1]
            need[s[l]] += 1
            if need[s[l]] > 0:
                missing += 1
            l += 1
    return best
```

</details>

## Stack

<a id="valid-parentheses"></a>
### Valid Parentheses · M

Is every bracket closed by the right type, in the right order?

**Remember:** A stack of plates: a closer must match the plate on top.

![Valid Parentheses, step by step](images/valid-parentheses.gif)

Easy · O(n) time, O(n) space · [LeetCode](https://leetcode.com/problems/valid-parentheses/) · [Code file](solutions/valid-parentheses.py)

<details><summary>Python solution</summary>

```python
def is_valid(s):
    pairs, stack = {")": "(", "]": "[", "}": "{"}, []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack
```

</details>

## Binary Search

<a id="find-minimum-in-rotated-sorted-array"></a>
### Find Minimum in Rotated Sorted Array

A sorted list was rotated. Find the smallest number.

**Remember:** If the middle is bigger than the right end, the drop (and the minimum) is to the right.

![Find Minimum in Rotated Sorted Array, step by step](images/find-minimum-in-rotated-sorted-array.gif)

Medium · O(log n) time · [LeetCode](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) · [Code file](solutions/find-minimum-in-rotated-sorted-array.py)

<details><summary>Python solution</summary>

```python
def find_min(nums):
    l, r = 0, len(nums) - 1
    while l < r:
        m = (l + r) // 2
        if nums[m] > nums[r]:
            l = m + 1
        else:
            r = m
    return nums[l]
```

</details>

<a id="search-in-rotated-sorted-array"></a>
### Search in Rotated Sorted Array

Find the target's position in a rotated sorted list.

**Remember:** One half is always sorted. Check if the target is inside that half.

![Search in Rotated Sorted Array, step by step](images/search-in-rotated-sorted-array.gif)

Medium · O(log n) time · [LeetCode](https://leetcode.com/problems/search-in-rotated-sorted-array/) · [Code file](solutions/search-in-rotated-sorted-array.py)

<details><summary>Python solution</summary>

```python
def search(nums, target):
    l, r = 0, len(nums) - 1
    while l <= r:
        m = (l + r) // 2
        if nums[m] == target:
            return m
        if nums[l] <= nums[m]:
            if nums[l] <= target < nums[m]:
                r = m - 1
            else:
                l = m + 1
        else:
            if nums[m] < target <= nums[r]:
                l = m + 1
            else:
                r = m - 1
    return -1
```

</details>

