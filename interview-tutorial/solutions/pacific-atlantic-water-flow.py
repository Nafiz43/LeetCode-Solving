"""Pacific Atlantic Water Flow (Medium)

Which cells can drain to both oceans?
Remember: Go backward: let each ocean climb uphill, then keep the cells both reached.
Cost: O(rows · cols) time
"""

def pacific_atlantic(h):
    R, C = len(h), len(h[0])

    def climb(starts):
        seen, stack = set(starts), list(starts)
        while stack:
            r, c = stack.pop()
            for x, y in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (0 <= x < R and 0 <= y < C and (x, y) not in seen
                        and h[x][y] >= h[r][c]):
                    seen.add((x, y))
                    stack.append((x, y))
        return seen

    pac = climb([(0, c) for c in range(C)] + [(r, 0) for r in range(R)])
    atl = climb([(R - 1, c) for c in range(C)] + [(r, C - 1) for r in range(R)])
    return sorted(pac & atl)


if __name__ == "__main__":
    assert pacific_atlantic([[1,2,2,3],[3,2,3,4],[2,4,5,3],[6,7,1,4]])==[(0,3),(1,3),(2,2),(3,0),(3,1)]
    print("ok")
