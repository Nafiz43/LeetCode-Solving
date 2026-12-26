"""Validate Binary Search Tree (Medium)

Is every node in a legal BST position?
Remember: Pass down a fence (low, high). Every value must stay inside its fence.
Cost: O(n) time
"""
from helpers import TR


def is_valid_bst(root, low=float("-inf"), high=float("inf")):
    if not root:
        return True
    if not low < root.val < high:
        return False
    return (is_valid_bst(root.left, low, root.val)
            and is_valid_bst(root.right, root.val, high))


if __name__ == "__main__":
    assert not is_valid_bst(TR([5,2,8,None,None,4,9]))
    assert is_valid_bst(TR([5,2,8,None,None,6,9]))
    print("ok")
