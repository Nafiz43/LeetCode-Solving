"""Linked List Cycle (Easy)

Does the list loop back on itself?
Remember: Tortoise and hare: on a circular track, the fast one laps the slow one.
Cost: O(n) time, O(1) space
"""
from helpers import LL


def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


if __name__ == "__main__":
    assert not has_cycle(LL([1,2,3]))
    loop = LL([1, 2, 3])
    loop.next.next.next = loop
    assert has_cycle(loop)
    print("ok")
