"""Invert Binary Tree (Easy)

Mirror the tree left to right.
Remember: At every node, swap the two children. Repeat below.
Cost: O(n) time
"""
from helpers import TR, UT


def invert_tree(root):
    if root:
        root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root


if __name__ == "__main__":
    assert UT(invert_tree(TR([4,2,7,1,3,6,9])))==UT(TR([4,7,2,9,6,3,1]))
    print("ok")
