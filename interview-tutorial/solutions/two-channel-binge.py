"""Two-Channel Binge (Medium)

Longest stretch of videos that uses at most two different channels.
Remember: Stretch right. When a third channel appears, squeeze left until one channel is gone.
Cost: O(n) time
"""
from collections import Counter


def two_channel_binge(videos):
    count, l, best = Counter(), 0, 0
    for r, ch in enumerate(videos):
        count[ch] += 1
        while len(count) > 2:
            count[videos[l]] -= 1
            if count[videos[l]] == 0:
                del count[videos[l]]
            l += 1
        best = max(best, r - l + 1)
    return best


if __name__ == "__main__":
    assert two_channel_binge('ABACCCA')==5
    assert two_channel_binge('')==0
    assert two_channel_binge('ABC')==2
    print("ok")
