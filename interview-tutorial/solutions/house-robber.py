"""House Robber (Medium)

Take the most money without robbing two neighbors.
Remember: At each house: rob it (plus the best from two back) or skip it (keep the last best).
Cost: O(n) time, O(1) space
"""

def rob(nums):
    two_back, last = 0, 0
    for x in nums:
        two_back, last = last, max(last, two_back + x)
    return last


if __name__ == "__main__":
    assert rob([2,7,9,3,4])==15
    print("ok")
