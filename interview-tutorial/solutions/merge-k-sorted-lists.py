"""Merge K Sorted Lists (Hard)

Merge many sorted lists into one.
Remember: Only the front of each list can be next. A min-heap picks the smallest front.
Cost: O(N log k) time for N nodes in k lists
"""
import heapq
from helpers import ListNode, LL, UL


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


if __name__ == "__main__":
    assert UL(merge_k_lists([LL([1,5,7]),LL([2,3]),None,LL([4,6])]))==[1,2,3,4,5,6,7]
    print("ok")
