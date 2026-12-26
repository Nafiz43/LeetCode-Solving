"""Turn the Outer Ring (Medium)

Rotate only the border of a grid clockwise by k steps. The inside stays still.
Remember: Unroll, shift, roll back: copy the ring into a list, slide it, then write it back.
Cost: O(rows + cols) time
"""

def turn_ring(grid, k):
    R, C = len(grid), len(grid[0])
    ring = ([(0, c) for c in range(C)]
            + [(r, C - 1) for r in range(1, R)]
            + [(R - 1, c) for c in range(C - 2, -1, -1)]
            + [(r, 0) for r in range(R - 2, 0, -1)])
    values = [grid[r][c] for r, c in ring]
    n = len(ring)
    for i, (r, c) in enumerate(ring):
        grid[r][c] = values[(i - k) % n]
    return grid


if __name__ == "__main__":
    assert turn_ring([[1,2,3,4],[5,6,7,8],[9,10,11,12]],2)==[[9,5,1,2],[10,6,7,3],[11,12,8,4]]
    assert turn_ring([[1,2],[3,4]],1)==[[3,1],[4,2]]
    print("ok")
