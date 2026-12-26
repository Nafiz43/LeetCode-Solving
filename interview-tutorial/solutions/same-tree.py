"""Same Tree (Easy)

Are two trees identical in shape and values?
Remember: Walk both trees in step, like tracing one drawing over another.
Cost: O(n) time
"""
from helpers import TR


def is_same_tree(p, q):
    if not p and not q:
        return True
    if not p or not q or p.val != q.val:
        return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)


if __name__ == "__main__":
    assert not is_same_tree(TR([1,2,3]),TR([1,2,4]))
    assert is_same_tree(TR([1,2]),TR([1,2]))
    print("ok")
