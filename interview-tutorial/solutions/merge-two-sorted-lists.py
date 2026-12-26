"""Merge Two Sorted Lists (Easy)

Zip two sorted lists into one sorted list.
Remember: Two sorted queues, one gate: the smaller front person goes through.
Cost: O(n + m) time, O(1) space
"""
from helpers import ListNode, LL, UL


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


if __name__ == "__main__":
    assert UL(merge_two_lists(LL([1,4,6]),LL([2,3,7,9])))==[1,2,3,4,6,7,9]
    print("ok")
