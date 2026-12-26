"""LRU Cache (Medium)

Store a limited number of items. When full, drop the one unused for longest.
Remember: A stack of papers on a desk: touch one and it goes on top. Throw away the bottom one.
Cost: O(1) per operation
"""
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity):
        self.capacity, self.data = capacity, OrderedDict()

    def get(self, key):
        if key not in self.data:
            return -1
        self.data.move_to_end(key)
        return self.data[key]

    def put(self, key, value):
        self.data[key] = value
        self.data.move_to_end(key)
        if len(self.data) > self.capacity:
            self.data.popitem(last=False)


if __name__ == "__main__":
    assert (lambda c:(c.put('a',1),c.put('b',2),c.put('c',3),c.get('a'),c.put('d',4),c.get('b'),c.get('a'))[3:])(LRUCache(3))==(1,None,-1,1)
    print("ok")
