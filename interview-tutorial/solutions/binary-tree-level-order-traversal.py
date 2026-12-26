"""Binary Tree Level Order Traversal (Medium)

Return the values row by row.
Remember: A queue: serve everyone in line now, and their children line up behind.
Cost: O(n) time
"""
from collections import deque
from helpers import TR


def level_order(root):
    out, q = [], deque([root] if root else [])
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        out.append(level)
    return out


if __name__ == "__main__":
    assert level_order(TR([3,9,20,4,None,15,7]))==[[3],[9,20],[4,15,7]]
    print("ok")
