"""Container With Most Water (Medium)

Pick two walls that hold the most water.
Remember: Start widest. Only the shorter wall can improve, so move that one.
Cost: O(n) time, O(1) space
"""

def max_area(h):
    l, r, best = 0, len(h) - 1, 0
    while l < r:
        best = max(best, (r - l) * min(h[l], h[r]))
        if h[l] < h[r]:
            l += 1
        else:
            r -= 1
    return best


if __name__ == "__main__":
    assert max_area([1,8,6,2,5,4,8,3,7])==49
    print("ok")
