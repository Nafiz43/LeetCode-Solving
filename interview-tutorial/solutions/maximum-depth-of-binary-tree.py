"""Maximum Depth of Binary Tree (Easy)

How many levels does the tree have?
Remember: Ask each child 'how deep are you?', take the larger answer, add 1 for yourself.
Cost: O(n) time
"""
from helpers import TR


def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


if __name__ == "__main__":
    assert max_depth(TR([3,9,20,None,None,15,7]))==3
    print("ok")
