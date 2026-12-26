"""Strongest Diagonal (Medium)

Which down-right diagonal has the largest sum?
Remember: Cells on the same diagonal share the same r − c. Use it as a hashmap key.
Cost: O(rows · cols) time
"""
from collections import defaultdict


def strongest_diagonal(grid):
    sums = defaultdict(int)
    for r, row in enumerate(grid):
        for c, x in enumerate(row):
            sums[r - c] += x
    return max(sums.values())


if __name__ == "__main__":
    assert strongest_diagonal([[3,1,8],[4,2,9],[7,5,6]])==11
    assert strongest_diagonal([[-4]])==-4
    print("ok")
