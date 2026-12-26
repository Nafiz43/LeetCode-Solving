"""Jump Game (Medium)

Each number is your longest jump. Can you reach the end?
Remember: Walk backward and drag the goal post: if you can reach it from here, the goal is now here.
Cost: O(n) time, O(1) space
"""

def can_jump(nums):
    goal = len(nums) - 1
    for i in range(len(nums) - 2, -1, -1):
        if i + nums[i] >= goal:
            goal = i
    return goal == 0


if __name__ == "__main__":
    assert can_jump([2,3,1,0,4])
    assert not can_jump([3,2,1,0,4])
    print("ok")
