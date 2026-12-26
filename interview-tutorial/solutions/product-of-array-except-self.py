"""Product of Array Except Self (Medium)

For each position, multiply every other number, without dividing.
Remember: Two sweeps: carry the left product rightward, then the right product leftward.
Cost: O(n) time, O(1) extra space
"""

def product_except_self(nums):
    out = [1] * len(nums)
    left = 1
    for i in range(len(nums)):
        out[i] = left
        left *= nums[i]
    right = 1
    for i in range(len(nums) - 1, -1, -1):
        out[i] *= right
        right *= nums[i]
    return out


if __name__ == "__main__":
    assert product_except_self([2,3,4,5])==[60,40,30,24]
    print("ok")
