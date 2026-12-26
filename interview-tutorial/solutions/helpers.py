"""Small classes and converters used by the linked list, tree and graph solutions."""


class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val, self.neighbors = val, neighbors or []


def LL(values):
    """List to linked list."""
    dummy = cur = ListNode()
    for x in values:
        cur.next = ListNode(x)
        cur = cur.next
    return dummy.next


def UL(head):
    """Linked list to list."""
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


def TR(values):
    """Level-order list (None for gaps) to tree."""
    nodes = [None if x is None else TreeNode(x) for x in values]
    for i, node in enumerate(nodes):
        if node:
            if 2 * i + 1 < len(nodes):
                node.left = nodes[2 * i + 1]
            if 2 * i + 2 < len(nodes):
                node.right = nodes[2 * i + 2]
    return nodes[0] if nodes else None


def UT(root):
    """Tree to nested tuples, for comparing two trees."""
    return None if not root else (root.val, UT(root.left), UT(root.right))
