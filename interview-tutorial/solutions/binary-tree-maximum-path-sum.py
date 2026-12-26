"""Binary Tree Maximum Path Sum (Hard)

The best total along any connected path.
Remember: Each node: score the arch (left + me + right), but hand up only one arm.
Cost: O(n) time
"""
from helpers import TR


def max_path_sum(root):
    best = float("-inf")

    def arm(node):
        nonlocal best
        if not node:
            return 0
        left = max(0, arm(node.left))
        right = max(0, arm(node.right))
        best = max(best, left + node.val + right)
        return node.val + max(left, right)

    arm(root)
    return best


if __name__ == "__main__":
    assert max_path_sum(TR([-10,9,20,None,None,15,7]))==42
    assert max_path_sum(TR([-3]))==-3
    print("ok")
