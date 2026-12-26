# Linked lists, trees and heap

[Back to the index](README.md)

## Linked List

<a id="reverse-linked-list"></a>
### Reverse Linked List

Turn every arrow around.

**Remember:** Save next, flip the arrow, step forward. Three hands: prev, cur, next.

![Reverse Linked List, step by step](images/reverse-linked-list.gif)

Easy · O(n) time, O(1) space · [LeetCode](https://leetcode.com/problems/reverse-linked-list/) · [Code file](solutions/reverse-linked-list.py)

<details><summary>Python solution</summary>

```python
def reverse_list(head):
    prev, cur = None, head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev, cur = cur, nxt
    return prev
```

</details>

<a id="merge-two-sorted-lists"></a>
### Merge Two Sorted Lists

Zip two sorted lists into one sorted list.

**Remember:** Two sorted queues, one gate: the smaller front person goes through.

![Merge Two Sorted Lists, step by step](images/merge-two-sorted-lists.gif)

Easy · O(n + m) time, O(1) space · [LeetCode](https://leetcode.com/problems/merge-two-sorted-lists/) · [Code file](solutions/merge-two-sorted-lists.py)

<details><summary>Python solution</summary>

```python
def merge_two_lists(a, b):
    dummy = tail = ListNode()
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next
```

</details>

<a id="linked-list-cycle"></a>
### Linked List Cycle

Does the list loop back on itself?

**Remember:** Tortoise and hare: on a circular track, the fast one laps the slow one.

![Linked List Cycle, step by step](images/linked-list-cycle.gif)

Easy · O(n) time, O(1) space · [LeetCode](https://leetcode.com/problems/linked-list-cycle/) · [Code file](solutions/linked-list-cycle.py)

<details><summary>Python solution</summary>

```python
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
```

</details>

<a id="reorder-list"></a>
### Reorder List

Rearrange to first, last, second, second-last, and so on.

**Remember:** Three moves you know: find the middle, reverse the back half, zip together.

![Reorder List, step by step](images/reorder-list.gif)

Medium · O(n) time, O(1) space · [LeetCode](https://leetcode.com/problems/reorder-list/) · [Code file](solutions/reorder-list.py)

<details><summary>Python solution</summary>

```python
def reorder_list(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    prev, cur = None, slow.next
    slow.next = None
    while cur:
        cur.next, prev, cur = prev, cur, cur.next
    a, b = head, prev
    while b:
        a.next, b.next, a, b = b, a.next, a.next, b.next
    return head
```

</details>

<a id="remove-nth-node-from-end-of-list"></a>
### Remove Nth Node From End of List

Delete the n-th node counting from the end, in one pass.

**Remember:** A rope of length n between two walkers: when the front hits the end, the back is in place.

![Remove Nth Node From End of List, step by step](images/remove-nth-node-from-end-of-list.gif)

Medium · O(length) time, O(1) space · [LeetCode](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) · [Code file](solutions/remove-nth-node-from-end-of-list.py)

<details><summary>Python solution</summary>

```python
def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    back = front = dummy
    for _ in range(n + 1):
        front = front.next
    while front:
        back, front = back.next, front.next
    back.next = back.next.next
    return dummy.next
```

</details>

<a id="merge-k-sorted-lists"></a>
### Merge K Sorted Lists

Merge many sorted lists into one.

**Remember:** Only the front of each list can be next. A min-heap picks the smallest front.

![Merge K Sorted Lists, step by step](images/merge-k-sorted-lists.gif)

Hard · O(N log k) time for N nodes in k lists · [LeetCode](https://leetcode.com/problems/merge-k-sorted-lists/) · [Code file](solutions/merge-k-sorted-lists.py)

<details><summary>Python solution</summary>

```python
def merge_k_lists(lists):
    heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
    heapq.heapify(heap)
    dummy = tail = ListNode()
    while heap:
        _, i, node = heapq.heappop(heap)
        tail.next = tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next
```

</details>

## Trees

<a id="invert-binary-tree"></a>
### Invert Binary Tree

Mirror the tree left to right.

**Remember:** At every node, swap the two children. Repeat below.

![Invert Binary Tree, step by step](images/invert-binary-tree.gif)

Easy · O(n) time · [LeetCode](https://leetcode.com/problems/invert-binary-tree/) · [Code file](solutions/invert-binary-tree.py)

<details><summary>Python solution</summary>

```python
def invert_tree(root):
    if root:
        root.left, root.right = invert_tree(root.right), invert_tree(root.left)
    return root
```

</details>

<a id="maximum-depth-of-binary-tree"></a>
### Maximum Depth of Binary Tree

How many levels does the tree have?

**Remember:** Ask each child 'how deep are you?', take the larger answer, add 1 for yourself.

![Maximum Depth of Binary Tree, step by step](images/maximum-depth-of-binary-tree.gif)

Easy · O(n) time · [LeetCode](https://leetcode.com/problems/maximum-depth-of-binary-tree/) · [Code file](solutions/maximum-depth-of-binary-tree.py)

<details><summary>Python solution</summary>

```python
def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))
```

</details>

<a id="same-tree"></a>
### Same Tree

Are two trees identical in shape and values?

**Remember:** Walk both trees in step, like tracing one drawing over another.

![Same Tree, step by step](images/same-tree.gif)

Easy · O(n) time · [LeetCode](https://leetcode.com/problems/same-tree/) · [Code file](solutions/same-tree.py)

<details><summary>Python solution</summary>

```python
def is_same_tree(p, q):
    if not p and not q:
        return True
    if not p or not q or p.val != q.val:
        return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)
```

</details>

<a id="subtree-of-another-tree"></a>
### Subtree of Another Tree

Does the small tree appear, complete, inside the big one?

**Remember:** Slide the small tree over every node and ask: same tree?

![Subtree of Another Tree, step by step](images/subtree-of-another-tree.gif)

Easy · O(n · m) time · [LeetCode](https://leetcode.com/problems/subtree-of-another-tree/) · [Code file](solutions/subtree-of-another-tree.py)

<details><summary>Python solution</summary>

```python
def is_subtree(root, sub):
    def same(a, b):
        if not a or not b:
            return a is b
        return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)

    if not root:
        return False
    return same(root, sub) or is_subtree(root.left, sub) or is_subtree(root.right, sub)
```

</details>

<a id="lowest-common-ancestor-of-a-binary-search-tree"></a>
### Lowest Common Ancestor of a BST

Find the lowest node that has both p and q below it (or is one of them).

**Remember:** Walk down from the root. The first fork where p and q part ways is the answer.

![Lowest Common Ancestor of a BST, step by step](images/lowest-common-ancestor-of-a-binary-search-tree.gif)

Medium · O(height) time · [LeetCode](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) · [Code file](solutions/lowest-common-ancestor-of-a-binary-search-tree.py)

<details><summary>Python solution</summary>

```python
def lowest_common_ancestor(root, p, q):
    while root:
        if p < root.val and q < root.val:
            root = root.left
        elif p > root.val and q > root.val:
            root = root.right
        else:
            return root.val
```

</details>

<a id="binary-tree-level-order-traversal"></a>
### Binary Tree Level Order Traversal

Return the values row by row.

**Remember:** A queue: serve everyone in line now, and their children line up behind.

![Binary Tree Level Order Traversal, step by step](images/binary-tree-level-order-traversal.gif)

Medium · O(n) time · [LeetCode](https://leetcode.com/problems/binary-tree-level-order-traversal/) · [Code file](solutions/binary-tree-level-order-traversal.py)

<details><summary>Python solution</summary>

```python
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
```

</details>

<a id="validate-binary-search-tree"></a>
### Validate Binary Search Tree

Is every node in a legal BST position?

**Remember:** Pass down a fence (low, high). Every value must stay inside its fence.

![Validate Binary Search Tree, step by step](images/validate-binary-search-tree.gif)

Medium · O(n) time · [LeetCode](https://leetcode.com/problems/validate-binary-search-tree/) · [Code file](solutions/validate-binary-search-tree.py)

<details><summary>Python solution</summary>

```python
def is_valid_bst(root, low=float("-inf"), high=float("inf")):
    if not root:
        return True
    if not low < root.val < high:
        return False
    return (is_valid_bst(root.left, low, root.val)
            and is_valid_bst(root.right, root.val, high))
```

</details>

<a id="kth-smallest-element-in-a-bst"></a>
### Kth Smallest Element in a BST

Find the k-th smallest value in a BST.

**Remember:** Left, me, right visits a BST in sorted order. Stop at the k-th visit.

![Kth Smallest Element in a BST, step by step](images/kth-smallest-element-in-a-bst.gif)

Medium · O(height + k) time · [LeetCode](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) · [Code file](solutions/kth-smallest-element-in-a-bst.py)

<details><summary>Python solution</summary>

```python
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
```

</details>

<a id="construct-binary-tree-from-preorder-and-inorder-traversal"></a>
### Construct Tree from Preorder and Inorder

Rebuild a tree from its two traversal lists.

**Remember:** Preorder tells you WHO is the root. Inorder tells you who is LEFT and RIGHT of it.

![Construct Tree from Preorder and Inorder, step by step](images/construct-binary-tree-from-preorder-and-inorder-traversal.gif)

Medium · O(n) time · [LeetCode](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) · [Code file](solutions/construct-binary-tree-from-preorder-and-inorder-traversal.py)

<details><summary>Python solution</summary>

```python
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
```

</details>

<a id="binary-tree-maximum-path-sum"></a>
### Binary Tree Maximum Path Sum

The best total along any connected path.

**Remember:** Each node: score the arch (left + me + right), but hand up only one arm.

![Binary Tree Maximum Path Sum, step by step](images/binary-tree-maximum-path-sum.gif)

Hard · O(n) time · [LeetCode](https://leetcode.com/problems/binary-tree-maximum-path-sum/) · [Code file](solutions/binary-tree-maximum-path-sum.py)

<details><summary>Python solution</summary>

```python
def max_path_sum(root):
    best = float("-inf")

    def arm(node):
        nonlocal best
        if not node:
            return 0
        left = max(0, arm(node.left))
        right = max(0, arm(node.right))
        best = max(best, left + node.val + right)
        return node.val + max(left, right)

    arm(root)
    return best
```

</details>

<a id="serialize-and-deserialize-binary-tree"></a>
### Serialize and Deserialize Binary Tree

Turn a tree into text and rebuild it exactly.

**Remember:** Write root, left, right, and mark every empty spot with N. Read it back in the same order.

![Serialize and Deserialize Binary Tree, step by step](images/serialize-and-deserialize-binary-tree.gif)

Hard · O(n) time · [LeetCode](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) · [Code file](solutions/serialize-and-deserialize-binary-tree.py)

<details><summary>Python solution</summary>

```python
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
```

</details>

## Heap

<a id="find-median-from-data-stream"></a>
### Find Median from Data Stream

Numbers keep arriving. Report the middle value at any time.

**Remember:** Two hills touching at the peak: small half (biggest on top), large half (smallest on top).

![Find Median from Data Stream, step by step](images/find-median-from-data-stream.gif)

Hard · O(log n) to add, O(1) to read · [LeetCode](https://leetcode.com/problems/find-median-from-data-stream/) · [Code file](solutions/find-median-from-data-stream.py)

<details><summary>Python solution</summary>

```python
class MedianFinder:
    def __init__(self):
        self.small, self.large = [], []  # small is negated: a max-heap

    def add_num(self, x):
        heapq.heappush(self.small, -x)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def find_median(self):
        if len(self.small) > len(self.large):
            return -self.small[0]
        return (-self.small[0] + self.large[0]) / 2
```

</details>

