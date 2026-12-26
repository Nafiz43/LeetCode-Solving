"""Longest Path in a Tree (Medium)

The most edges between any two nodes of a tree.
Remember: Each node: join my two deepest arms, but hand up only the longer one.
Cost: O(n) time
"""
from helpers import TR


def longest_path(root):
    best = 0

    def depth(node):
        nonlocal best
        if not node:
            return 0
        left, right = depth(node.left), depth(node.right)
        best = max(best, left + right)
        return 1 + max(left, right)

    depth(root)
    return best


if __name__ == "__main__":
    assert longest_path(TR([1,2,3,4,5,None,None,6]))==4
    assert longest_path(None)==0
    print("ok")
