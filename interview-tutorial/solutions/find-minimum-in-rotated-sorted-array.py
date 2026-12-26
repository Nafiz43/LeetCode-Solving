"""Find Minimum in Rotated Sorted Array (Medium)

A sorted list was rotated. Find the smallest number.
Remember: If the middle is bigger than the right end, the drop (and the minimum) is to the right.
Cost: O(log n) time
"""

def find_min(nums):
    l, r = 0, len(nums) - 1
    while l < r:
        m = (l + r) // 2
        if nums[m] > nums[r]:
            l = m + 1
        else:
            r = m
    return nums[l]


if __name__ == "__main__":
    assert find_min([4,5,6,7,8,1,2])==1
    assert find_min([1,2,3])==1
    print("ok")
