"""Course Schedule (Medium)

Can you finish all courses given their prerequisites?
Remember: Peel the onion: take any course with 0 prerequisites left. If you get stuck, there is a cycle.
Cost: O(courses + prerequisites) time
"""
from collections import defaultdict, deque


def can_finish(n, prerequisites):
    need, unlocks = [0] * n, defaultdict(list)
    for course, before in prerequisites:
        need[course] += 1
        unlocks[before].append(course)
    q, done = deque(c for c in range(n) if need[c] == 0), 0
    while q:
        c = q.popleft()
        done += 1
        for nxt in unlocks[c]:
            need[nxt] -= 1
            if need[nxt] == 0:
                q.append(nxt)
    return done == n


if __name__ == "__main__":
    assert can_finish(5,[[1,0],[2,0],[3,1],[3,2],[4,3]])
    assert not can_finish(2,[[0,1],[1,0]])
    print("ok")
