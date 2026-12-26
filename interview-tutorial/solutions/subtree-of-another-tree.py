"""Subtree of Another Tree (Easy)

Does the small tree appear, complete, inside the big one?
Remember: Slide the small tree over every node and ask: same tree?
Cost: O(n · m) time
"""
from helpers import TR


def is_subtree(root, sub):
    def same(a, b):
        if not a or not b:
            return a is b
        return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)

    if not root:
        return False
    return same(root, sub) or is_subtree(root.left, sub) or is_subtree(root.right, sub)


if __name__ == "__main__":
    assert is_subtree(TR([3,4,5,1,2]),TR([4,1,2]))
    assert not is_subtree(TR([3,4,5,1,2,None,None,None,None,0]),TR([4,1,2]))
    print("ok")
