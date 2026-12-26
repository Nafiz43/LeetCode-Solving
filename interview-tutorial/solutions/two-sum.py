"""Two Sum (Easy)

Find the two positions whose numbers add up to the target.
Remember: Each number asks the map: is my missing half already here?
Cost: O(n) time, O(n) space
"""

def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i


if __name__ == "__main__":
    assert two_sum([3,8,11,5,15],16)==[2,3]
    print("ok")
