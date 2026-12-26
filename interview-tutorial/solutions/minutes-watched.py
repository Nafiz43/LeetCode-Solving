"""Minutes Watched (Medium)

Sessions look like '09:50-10:15'. Add up the minutes. A session may run past midnight.
Remember: Turn every clock time into minutes since midnight. Then % 1440 fixes midnight for free.
Cost: O(n) time
"""

def minutes_watched(sessions):
    def minutes(t):
        h, m = t.split(":")
        return int(h) * 60 + int(m)

    total = 0
    for s in sessions:
        start, end = s.split("-")
        total += (minutes(end) - minutes(start)) % 1440
    return total


if __name__ == "__main__":
    assert minutes_watched(['09:50-10:15','23:40-00:20','12:00-12:05'])==70
    assert minutes_watched([])==0
    print("ok")
