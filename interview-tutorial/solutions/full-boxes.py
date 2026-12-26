"""Full Boxes (Medium)

Boxes hold k items. Count the continuous runs of orders whose total fills boxes exactly (divisible by k).
Remember: If two running totals leave the same remainder, the part between them divides evenly.
Cost: O(n) time, O(k) space
"""
from collections import Counter


def full_boxes(orders, k):
    seen, total, count = Counter({0: 1}), 0, 0
    for x in orders:
        total = (total + x) % k
        count += seen[total]
        seen[total] += 1
    return count


if __name__ == "__main__":
    assert full_boxes([4,5,3,2,1],5)==4
    assert all(full_boxes(a,3)==sum(sum(a[i:j])%3==0 for i in range(len(a)) for j in range(i+1,len(a)+1)) for a in ([1,2,3,4],[3,3,3],[-1,4,5]))
    print("ok")
