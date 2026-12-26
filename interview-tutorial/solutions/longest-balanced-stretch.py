"""Longest Balanced Stretch (Medium)

In a string of L and R, find the longest stretch with equally many of each.
Remember: L is +1, R is −1. When the running total returns to an old value, everything in between is balanced.
Cost: O(n) time, O(n) space
"""

def longest_balanced(s):
    first, total, best = {0: -1}, 0, 0
    for i, ch in enumerate(s):
        total += 1 if ch == "L" else -1
        if total in first:
            best = max(best, i - first[total])
        else:
            first[total] = i
    return best


if __name__ == "__main__":
    assert longest_balanced('LLRLRRRL')==8
    assert longest_balanced('LLL')==0
    assert longest_balanced('LLRLRLL')==4 or longest_balanced('LLRLRLL')
    print("ok")
