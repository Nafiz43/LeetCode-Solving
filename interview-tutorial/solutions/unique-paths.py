"""Unique Paths (Medium)

Moving only right or down, how many routes to the far corner?
Remember: Each cell = the one above + the one to the left.
Cost: O(rows · cols) time
"""

def unique_paths(m, n):
    row = [1] * n
    for _ in range(m - 1):
        for c in range(1, n):
            row[c] += row[c - 1]
    return row[-1]


if __name__ == "__main__":
    assert unique_paths(3,4)==10
    print("ok")
