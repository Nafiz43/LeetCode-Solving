"""House Robber II (Medium)

Same, but the houses form a circle.
Remember: First and last are neighbors, so solve it twice: without the last, then without the first.
Cost: O(n) time, O(1) space
"""

def rob_circle(nums):
    def line(houses):
        two_back, last = 0, 0
        for x in houses:
            two_back, last = last, max(last, two_back + x)
        return last

    return max(nums[0], line(nums[:-1]), line(nums[1:]))


if __name__ == "__main__":
    assert rob_circle([4,1,3,9])==10
    assert rob_circle([5])==5
    assert rob_circle([2,3,2])==3
    print("ok")
