"""Merge Intervals (Medium)

Combine every group of overlapping intervals.
Remember: Sort by start. Each one either stretches the last block or starts a new block.
Cost: O(n log n) time
"""

def merge(intervals):
    out = []
    for s, e in sorted(intervals):
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out


if __name__ == "__main__":
    assert merge([[8,10],[1,4],[3,6],[9,12]])==[[1,6],[8,12]]
    print("ok")
