"""Combination Sum (Medium)

All ways to reach the target, reusing numbers freely.
Remember: At each number: take it again, or move on for good. Undo when you overshoot.
Cost: Exponential in target ÷ smallest number
"""

def combination_sum(nums, target):
    out, path = [], []

    def go(i, left):
        if left == 0:
            out.append(path[:])
            return
        if i == len(nums) or left < 0:
            return
        path.append(nums[i])
        go(i, left - nums[i])
        path.pop()
        go(i + 1, left)

    go(0, target)
    return out


if __name__ == "__main__":
    assert combination_sum([2,3,5],5)==[[2,3],[5]]
    print("ok")
