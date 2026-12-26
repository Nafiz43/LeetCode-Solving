"""Serialize and Deserialize Binary Tree (Hard)

Turn a tree into text and rebuild it exactly.
Remember: Write root, left, right, and mark every empty spot with N. Read it back in the same order.
Cost: O(n) time
"""
from helpers import TreeNode, TR, UT


def serialize(root):
    if not root:
        return "N"
    return f"{root.val},{serialize(root.left)},{serialize(root.right)}"

def deserialize(data):
    parts = iter(data.split(","))

    def build():
        x = next(parts)
        if x == "N":
            return None
        node = TreeNode(int(x))
        node.left = build()
        node.right = build()
        return node

    return build()


if __name__ == "__main__":
    assert serialize(TR([1,2,3,None,None,4]))=='1,2,N,N,3,4,N,N,N'
    assert UT(deserialize(serialize(TR([1,2,3,None,None,4]))))==UT(TR([1,2,3,None,None,4]))
    print("ok")
