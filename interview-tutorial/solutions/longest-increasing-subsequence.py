"""Longest Increasing Subsequence (Medium)

Longest rising sequence, skipping numbers if needed.
Remember: Keep the smallest possible tail for each length. New number: extend, or lower a tail.
Cost: O(n log n) time
"""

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


if __name__ == "__main__":
    assert length_of_lis([10,9,2,5,3,7,11,8])==4
    assert length_of_lis([7,7])==1
    print("ok")
