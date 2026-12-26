"""Find Median from Data Stream (Hard)

Numbers keep arriving. Report the middle value at any time.
Remember: Two hills touching at the peak: small half (biggest on top), large half (smallest on top).
Cost: O(log n) to add, O(1) to read
"""
import heapq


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


if __name__ == "__main__":
    assert (lambda m:[(m.add_num(x),m.find_median())[1] for x in [5,2,8,3,9,7]])(MedianFinder())==[5,3.5,5,4,5,6]
    print("ok")
