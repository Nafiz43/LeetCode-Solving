"""Third-Highest Score, Live (Medium)

Scores arrive one at a time. After each, report the k-th highest so far.
Remember: Keep a VIP room with k seats. The lowest person in the room is the k-th highest.
Cost: O(n log k) time, O(k) space
"""
import heapq


def kth_highest_live(scores, k):
    heap, out = [], []
    for x in scores:
        heapq.heappush(heap, x)
        if len(heap) > k:
            heapq.heappop(heap)
        out.append(heap[0] if len(heap) == k else None)
    return out


if __name__ == "__main__":
    assert kth_highest_live([40,70,20,90,50,80],3)==[None,None,20,40,50,70]
    print("ok")
