"""Construct Tree from Preorder and Inorder (Medium)

Rebuild a tree from its two traversal lists.
Remember: Preorder tells you WHO is the root. Inorder tells you who is LEFT and RIGHT of it.
Cost: O(n) time
"""
from helpers import TreeNode, TR, UT


def build_tree(preorder, inorder):
    where = {v: i for i, v in enumerate(inorder)}
    order = iter(preorder)

    def build(lo, hi):
        if lo > hi:
            return None
        root = TreeNode(next(order))
        m = where[root.val]
        root.left = build(lo, m - 1)
        root.right = build(m + 1, hi)
        return root

    return build(0, len(inorder) - 1)


if __name__ == "__main__":
    assert UT(build_tree([3,9,20,15,7],[9,3,15,20,7]))==UT(TR([3,9,20,None,None,15,7]))
    print("ok")
