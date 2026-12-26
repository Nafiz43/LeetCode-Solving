"""Reverse Linked List (Easy)

Turn every arrow around.
Remember: Save next, flip the arrow, step forward. Three hands: prev, cur, next.
Cost: O(n) time, O(1) space
"""
from helpers import LL, UL


def reverse_list(head):
    prev, cur = None, head
    while cur:
        nxt = cur.next
        cur.next = prev
        prev, cur = cur, nxt
    return prev


if __name__ == "__main__":
    assert UL(reverse_list(LL([1,2,3,4])))==[4,3,2,1]
    assert reverse_list(None) is None
    print("ok")
