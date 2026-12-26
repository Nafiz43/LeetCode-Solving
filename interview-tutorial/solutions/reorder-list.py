"""Reorder List (Medium)

Rearrange to first, last, second, second-last, and so on.
Remember: Three moves you know: find the middle, reverse the back half, zip together.
Cost: O(n) time, O(1) space
"""
from helpers import LL, UL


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


if __name__ == "__main__":
    assert UL(reorder_list(LL([1,2,3,4,5])))==[1,5,2,4,3]
    assert UL(reorder_list(LL([1,2,3,4])))==[1,4,2,3]
    print("ok")
