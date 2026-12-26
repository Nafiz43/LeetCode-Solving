"""Kth Smallest Element in a BST (Medium)

Find the k-th smallest value in a BST.
Remember: Left, me, right visits a BST in sorted order. Stop at the k-th visit.
Cost: O(height + k) time
"""
from helpers import TR


def kth_smallest(root, k):
    stack, node = [], root
    while True:
        while node:
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right


if __name__ == "__main__":
    assert kth_smallest(TR([5,3,6,2,4,None,None,1]),3)==3
    print("ok")
