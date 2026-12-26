"""3Sum (Medium)

Find all unique triples that add up to 0.
Remember: Fix one number, then squeeze the rest from both sides.
Cost: O(n²) time
"""

def three_sum(nums):
    nums.sort()
    out = []
    for i in range(len(nums) - 2):
        if i and nums[i] == nums[i - 1]:
            continue
        l, r = i + 1, len(nums) - 1
        while l < r:
            total = nums[i] + nums[l] + nums[r]
            if total < 0:
                l += 1
            elif total > 0:
                r -= 1
            else:
                out.append([nums[i], nums[l], nums[r]])
                l += 1
                while l < r and nums[l] == nums[l - 1]:
                    l += 1
    return out


if __name__ == "__main__":
    assert three_sum([-1,0,1,2,-1,-4])==[[-1,-1,2],[-1,0,1]]
    assert three_sum([0,0,0,0])==[[0,0,0]]
    print("ok")
