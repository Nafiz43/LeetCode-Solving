"""Lowest Common Ancestor of a BST (Medium)

Find the lowest node that has both p and q below it (or is one of them).
Remember: Walk down from the root. The first fork where p and q part ways is the answer.
Cost: O(height) time
"""
from helpers import TR


def lowest_common_ancestor(root, p, q):
    while root:
        if p < root.val and q < root.val:
            root = root.left
        elif p > root.val and q > root.val:
            root = root.right
        else:
            return root.val


if __name__ == "__main__":
    assert lowest_common_ancestor(TR([6,2,8,0,4,7,9,None,None,3,5]),3,5)==4
    print("ok")
