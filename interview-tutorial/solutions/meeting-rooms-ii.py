"""Meeting Rooms II (Medium)

How many rooms are needed at once?
Remember: A door counter: +1 at each start, −1 at each end. The highest count is the answer.
Cost: O(n log n) time
"""

def min_meeting_rooms(meetings):
    events = sorted([(s, 1) for s, e in meetings] + [(e, -1) for s, e in meetings])
    rooms = best = 0
    for _, change in events:
        rooms += change
        best = max(best, rooms)
    return best


if __name__ == "__main__":
    assert min_meeting_rooms([[1,5],[2,7],[4,6],[6,9]])==3
    assert min_meeting_rooms([[1,2],[2,3]])==1
    print("ok")
