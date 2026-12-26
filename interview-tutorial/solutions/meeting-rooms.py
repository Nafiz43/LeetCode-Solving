"""Meeting Rooms (Easy)

Can one person attend every meeting?
Remember: Sort by start. Trouble only comes from neighbors: does the next start before this one ends?
Cost: O(n log n) time
"""

def can_attend(meetings):
    meetings.sort()
    return all(a[1] <= b[0] for a, b in zip(meetings, meetings[1:]))


if __name__ == "__main__":
    assert not can_attend([[9,10],[13,15],[11,14]])
    assert can_attend([[9,10],[10,11]])
    print("ok")
