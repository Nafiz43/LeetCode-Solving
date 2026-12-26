"""Maximum Product Subarray (Medium)

The largest product of a continuous stretch.
Remember: Carry both the biggest and the smallest: a negative number swaps them.
Cost: O(n) time, O(1) space
"""

def max_product(nums):
    hi = lo = best = nums[0]
    for x in nums[1:]:
        options = (x, hi * x, lo * x)
        hi, lo = max(options), min(options)
        best = max(best, hi)
    return best


if __name__ == "__main__":
    assert max_product([2,3,-2,4,-1])==48
    assert max_product([-2,0,-1])==0
    print("ok")
