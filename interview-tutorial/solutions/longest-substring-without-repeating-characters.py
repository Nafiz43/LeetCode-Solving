"""Longest Substring Without Repeating Characters (Medium)

Length of the longest stretch with no repeated letter.
Remember: A stretchy window: when a letter repeats, jump the left edge past its old copy.
Cost: O(n) time
"""

def length_of_longest_substring(s):
    last, l, best = {}, 0, 0
    for r, ch in enumerate(s):
        if last.get(ch, -1) >= l:
            l = last[ch] + 1
        last[ch] = r
        best = max(best, r - l + 1)
    return best


if __name__ == "__main__":
    assert length_of_longest_substring('abcbdea')==5
    assert length_of_longest_substring('abba')==2
    print("ok")
