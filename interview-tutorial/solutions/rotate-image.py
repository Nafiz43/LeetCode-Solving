"""Rotate Image (Medium)

Turn a square grid 90° clockwise, in place.
Remember: Flip over the diagonal, then mirror each row.
Cost: O(n²) time, O(1) space
"""

def rotate(m):
    n = len(m)
    for r in range(n):
        for c in range(r + 1, n):
            m[r][c], m[c][r] = m[c][r], m[r][c]
    for row in m:
        row.reverse()
    return m


if __name__ == "__main__":
    assert rotate([[1,2,3],[4,5,6],[7,8,9]])==[[7,4,1],[8,5,2],[9,6,3]]
    print("ok")
