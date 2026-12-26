"""Top K Frequent Elements (Medium)

Return the k numbers that appear most often.
Remember: Shelves numbered by count: file each number on its shelf, then read from the top shelf down.
Cost: O(n) time, O(n) space
"""
from collections import Counter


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


if __name__ == "__main__":
    assert top_k_frequent([5,9,5,2,9,5],2)==[5,9]
    print("ok")
