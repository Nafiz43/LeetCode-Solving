"""Shortest Path in a Grid (Medium)

Fewest steps from the top-left to the bottom-right, around walls (up, down, left, right).
Remember: Drop a stone in water: the ripple reaches every cell in the fewest steps.
Cost: O(rows · cols) time
"""
from collections import deque


def shortest_path(grid):
    R, C = len(grid), len(grid[0])
    if grid[0][0] == "#":
        return -1
    dist, q = {(0, 0): 0}, deque([(0, 0)])
    while q:
        r, c = q.popleft()
        if (r, c) == (R - 1, C - 1):
            return dist[(r, c)]
        for x, y in ((r, c + 1), (r + 1, c), (r, c - 1), (r - 1, c)):
            if (0 <= x < R and 0 <= y < C and grid[x][y] == "."
                    and (x, y) not in dist):
                dist[(x, y)] = dist[(r, c)] + 1
                q.append((x, y))
    return -1


if __name__ == "__main__":
    assert shortest_path(['..#.','.#..','....'])==5
    assert shortest_path(['.#','#.'])==-1
    print("ok")
