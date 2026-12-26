"""Minimum Window Substring (Hard)

Shortest stretch of s containing every letter of t.
Remember: Stretch right until it has everything, then squeeze from the left until it breaks.
Cost: O(n + m) time
"""
from collections import Counter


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


if __name__ == "__main__":
    assert min_window('ADBECAB','ABC')=='CAB'
    assert min_window('a','aa')==''
    assert min_window('ADOBECODEBANC','ABC')=='BANC'
    print("ok")
