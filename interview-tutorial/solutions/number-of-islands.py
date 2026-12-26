"""Number of Islands (Medium)

Count the separate patches of land.
Remember: Spot land, then flood the whole island so you never count it twice.
Cost: O(rows · cols) time
"""

def num_islands(grid):
    R, C, count = len(grid), len(grid[0]), 0

    def sink(r, c):
        if 0 <= r < R and 0 <= c < C and grid[r][c] == "1":
            grid[r][c] = "0"
            sink(r + 1, c)
            sink(r - 1, c)
            sink(r, c + 1)
            sink(r, c - 1)

    for r in range(R):
        for c in range(C):
            if grid[r][c] == "1":
                count += 1
                sink(r, c)
    return count


if __name__ == "__main__":
    assert num_islands([list('11001'),list('01001'),list('00000'),list('10110')])==4
    print("ok")
