"""In-Step Pairs (Medium)

Count pairs i < j where the values differ by exactly as much as the positions: a[j] − a[i] = j − i.
Remember: Move each index to its own side: a[j] − j = a[i] − i. Now it is just counting equal numbers.
Cost: O(n) time, O(n) space
"""
from collections import Counter


def in_step_pairs(a):
    seen, count = Counter(), 0
    for i, x in enumerate(a):
        count += seen[x - i]
        seen[x - i] += 1
    return count


if __name__ == "__main__":
    assert in_step_pairs([3,4,1,6,3])==4
    assert all(in_step_pairs(a)==sum(a[j]-a[i]==j-i for j in range(len(a)) for i in range(j)) for a in ([3,4,1,6,3],[1,2,3,4],[5,5]))
    print("ok")
