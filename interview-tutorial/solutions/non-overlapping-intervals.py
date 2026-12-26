"""Non-overlapping Intervals (Medium)

Fewest intervals to remove so none overlap.
Remember: Sort by end. Whoever finishes first leaves the most room, so keep them.
Cost: O(n log n) time
"""

def erase_overlap_intervals(intervals):
    removed, end = 0, float("-inf")
    for s, e in sorted(intervals, key=lambda x: x[1]):
        if s >= end:
            end = e
        else:
            removed += 1
    return removed


if __name__ == "__main__":
    assert erase_overlap_intervals([[1,3],[2,5],[4,6],[5,9],[7,8]])==2
    print("ok")
