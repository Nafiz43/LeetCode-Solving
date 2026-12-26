"""Patrol Robot (Medium)

A robot starts at the top-left facing right. It turns right when blocked. How many different cells does it visit before it repeats itself?
Remember: Keep four directions in a list. Turning right is (d + 1) % 4. Stop when the same cell AND direction come back.
Cost: O(rows · cols) time
"""

def patrol(grid):
    R, C = len(grid), len(grid[0])
    steps = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    r = c = d = 0
    states, cells = set(), set()
    while (r, c, d) not in states:
        states.add((r, c, d))
        cells.add((r, c))
        nr, nc = r + steps[d][0], c + steps[d][1]
        if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == ".":
            r, c = nr, nc
        else:
            d = (d + 1) % 4
    return len(cells)


if __name__ == "__main__":
    assert patrol(['...#','.#..','....'])==8
    assert patrol(['.'])==1
    assert patrol(['.#','#.'])==1
    print("ok")
