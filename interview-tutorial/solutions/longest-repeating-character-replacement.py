"""Longest Repeating Character Replacement (Medium)

Change at most k letters: how long can one repeated letter run?
Remember: Window length minus its most common letter = letters to repaint. Keep that ≤ k.
Cost: O(n) time
"""
from collections import defaultdict


def character_replacement(s, k):
    count, l, top = defaultdict(int), 0, 0
    for r, ch in enumerate(s):
        count[ch] += 1
        top = max(top, count[ch])
        if (r - l + 1) - top > k:
            count[s[l]] -= 1
            l += 1
    return len(s) - l


if __name__ == "__main__":
    assert character_replacement('AABABBA',1)==4
    assert character_replacement('ABAB',2)==4
    print("ok")
