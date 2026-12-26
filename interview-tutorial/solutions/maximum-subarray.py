"""Maximum Subarray (Medium)

The largest sum of a continuous stretch.
Remember: If your running total has gone negative, drop it and start fresh.
Cost: O(n) time, O(1) space
"""

def max_sub_array(nums):
    best, total = nums[0], 0
    for x in nums:
        total = max(total, 0) + x
        best = max(best, total)
    return best


if __name__ == "__main__":
    assert max_sub_array([-2,3,-1,4,-6,5])==6
    assert max_sub_array([-3])==-3
    print("ok")
