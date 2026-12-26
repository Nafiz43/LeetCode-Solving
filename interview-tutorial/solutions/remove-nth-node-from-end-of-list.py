"""Remove Nth Node From End of List (Medium)

Delete the n-th node counting from the end, in one pass.
Remember: A rope of length n between two walkers: when the front hits the end, the back is in place.
Cost: O(length) time, O(1) space
"""
from helpers import ListNode, LL, UL


def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    back = front = dummy
    for _ in range(n + 1):
        front = front.next
    while front:
        back, front = back.next, front.next
    back.next = back.next.next
    return dummy.next


if __name__ == "__main__":
    assert UL(remove_nth_from_end(LL([1,2,3,4,5]),2))==[1,2,3,5]
    assert UL(remove_nth_from_end(LL([1]),1))==[]
    print("ok")
