"""Search in Rotated Sorted Array (Medium)

Find the target's position in a rotated sorted list.
Remember: One half is always sorted. Check if the target is inside that half.
Cost: O(log n) time
"""

def search(nums, target):
    l, r = 0, len(nums) - 1
    while l <= r:
        m = (l + r) // 2
        if nums[m] == target:
            return m
        if nums[l] <= nums[m]:
            if nums[l] <= target < nums[m]:
                r = m - 1
            else:
                l = m + 1
        else:
            if nums[m] < target <= nums[r]:
                l = m + 1
            else:
                r = m - 1
    return -1


if __name__ == "__main__":
    assert search([6,7,8,9,1,2,3,4],2)==5
    assert search([1],0)==-1
    assert all(search([6,7,8,9,1,2,3,4],x)==i for i,x in enumerate([6,7,8,9,1,2,3,4]))
    print("ok")
