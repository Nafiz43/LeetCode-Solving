"""Contains Duplicate (Easy)

Does any number appear twice?
Remember: Guest list at the door: if the name is already on it, you found a repeat.
Cost: O(n) time, O(n) space
"""

def contains_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False


if __name__ == "__main__":
    assert contains_duplicate([4,1,7,3,1])
    assert not contains_duplicate([1,2])
    print("ok")
