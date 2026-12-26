# Live interview practice

[Back to the index](README.md)

## Live interview practice

<a id="shortest-path-in-a-grid"></a>
### Shortest Path in a Grid

Fewest steps from the top-left to the bottom-right, around walls (up, down, left, right).

**Remember:** Drop a stone in water: the ripple reaches every cell in the fewest steps.

![Shortest Path in a Grid, step by step](images/shortest-path-in-a-grid.gif)

Medium · O(rows · cols) time · [Similar on LeetCode: Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) · [Code file](solutions/shortest-path-in-a-grid.py)

<details><summary>Python solution</summary>

```python
def shortest_path(grid):
    R, C = len(grid), len(grid[0])
    if grid[0][0] == "#":
        return -1
    dist, q = {(0, 0): 0}, deque([(0, 0)])
    while q:
        r, c = q.popleft()
        if (r, c) == (R - 1, C - 1):
            return dist[(r, c)]
        for x, y in ((r, c + 1), (r + 1, c), (r, c - 1), (r - 1, c)):
            if (0 <= x < R and 0 <= y < C and grid[x][y] == "."
                    and (x, y) not in dist):
                dist[(x, y)] = dist[(r, c)] + 1
                q.append((x, y))
    return -1
```

</details>

<a id="longest-path-in-a-tree"></a>
### Longest Path in a Tree

The most edges between any two nodes of a tree.

**Remember:** Each node: join my two deepest arms, but hand up only the longer one.

![Longest Path in a Tree, step by step](images/longest-path-in-a-tree.gif)

Medium · O(n) time · [Similar on LeetCode: Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) · [Code file](solutions/longest-path-in-a-tree.py)

<details><summary>Python solution</summary>

```python
def longest_path(root):
    best = 0

    def depth(node):
        nonlocal best
        if not node:
            return 0
        left, right = depth(node.left), depth(node.right)
        best = max(best, left + right)
        return 1 + max(left, right)

    depth(root)
    return best
```

</details>

<a id="lru-cache"></a>
### LRU Cache

Store a limited number of items. When full, drop the one unused for longest.

**Remember:** A stack of papers on a desk: touch one and it goes on top. Throw away the bottom one.

![LRU Cache, step by step](images/lru-cache.gif)

Medium · O(1) per operation · [Similar on LeetCode: LRU Cache](https://leetcode.com/problems/lru-cache/) · [Code file](solutions/lru-cache.py)

<details><summary>Python solution</summary>

```python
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
```

</details>

