"""Longest Consecutive Sequence (Medium)

Length of the longest run like 1, 2, 3, 4, in any order.
Remember: Only start counting at a number with no left neighbor.
Cost: O(n) time, O(n) space
"""

def longest_consecutive(nums):
    s, best = set(nums), 0
    for x in s:
        if x - 1 not in s:
            n = 1
            while x + n in s:
                n += 1
            best = max(best, n)
    return best


if __name__ == "__main__":
    assert longest_consecutive([50,4,20,1,3,2])==4
    print("ok")
