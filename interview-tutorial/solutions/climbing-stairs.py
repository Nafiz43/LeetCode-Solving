"""Climbing Stairs (Easy)

Taking 1 or 2 steps at a time, how many ways to reach the top?
Remember: You arrive from one step below or two below: add those two numbers.
Cost: O(n) time, O(1) space
"""

def climb_stairs(n):
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b


if __name__ == "__main__":
    assert [climb_stairs(i) for i in (1,2,3,6)]==[1,2,3,13]
    print("ok")
