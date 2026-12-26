"""Set Matrix Zeroes (Medium)

If a cell is 0, clear its whole row and column.
Remember: Look first, write later: put sticky notes on the first row and column.
Cost: O(rows · cols) time, O(1) space
"""

def set_zeroes(m):
    R, C = len(m), len(m[0])
    first_col = any(m[r][0] == 0 for r in range(R))
    for r in range(R):
        for c in range(1, C):
            if m[r][c] == 0:
                m[r][0] = m[0][c] = 0
    for r in range(R - 1, -1, -1):
        for c in range(1, C):
            if m[r][0] == 0 or m[0][c] == 0:
                m[r][c] = 0
        if first_col:
            m[r][0] = 0
    return m


if __name__ == "__main__":
    assert set_zeroes([[1,2,3,4],[5,0,7,8],[9,1,2,0]])==[[1,0,3,0],[0,0,0,0],[0,0,0,0]]
    assert set_zeroes([[0,1],[1,1]])==[[0,0],[0,1]]
    assert set_zeroes([[1,0],[1,1]])==[[0,0],[1,0]]
    print("ok")
