"""Insert Interval (Medium)

Add one interval to a sorted list, merging overlaps.
Remember: Three groups: ends before me (keep), touches me (absorb), starts after me (keep).
Cost: O(n) time
"""

def insert(intervals, new):
    out = []
    for i, (s, e) in enumerate(intervals):
        if e < new[0]:
            out.append([s, e])
        elif s > new[1]:
            return out + [new] + intervals[i:]
        else:
            new = [min(s, new[0]), max(e, new[1])]
    return out + [new]


if __name__ == "__main__":
    assert insert([[1,2],[3,5],[6,7],[9,11]],[4,8])==[[1,2],[3,8],[9,11]]
    assert insert([],[1,2])==[[1,2]]
    print("ok")
