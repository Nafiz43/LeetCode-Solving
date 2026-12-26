# Backtracking, tries and graphs

[Back to the index](README.md)

## Backtracking

<a id="combination-sum"></a>
### Combination Sum

All ways to reach the target, reusing numbers freely.

**Remember:** At each number: take it again, or move on for good. Undo when you overshoot.

![Combination Sum, step by step](images/combination-sum.gif)

Medium · Exponential in target ÷ smallest number · [LeetCode](https://leetcode.com/problems/combination-sum/) · [Code file](solutions/combination-sum.py)

<details><summary>Python solution</summary>

```python
def combination_sum(nums, target):
    out, path = [], []

    def go(i, left):
        if left == 0:
            out.append(path[:])
            return
        if i == len(nums) or left < 0:
            return
        path.append(nums[i])
        go(i, left - nums[i])
        path.pop()
        go(i + 1, left)

    go(0, target)
    return out
```

</details>

<a id="word-search"></a>
### Word Search

Can you trace the word through neighboring cells?

**Remember:** Walk letter by letter, dropping breadcrumbs. Pick them up when you back out.

![Word Search, step by step](images/word-search.gif)

Medium · O(rows · cols · 3^length) time · [LeetCode](https://leetcode.com/problems/word-search/) · [Code file](solutions/word-search.py)

<details><summary>Python solution</summary>

```python
def exist(board, word):
    R, C = len(board), len(board[0])

    def go(r, c, i):
        if i == len(word):
            return True
        if not (0 <= r < R and 0 <= c < C) or board[r][c] != word[i]:
            return False
        board[r][c] = "#"
        ok = (go(r, c + 1, i + 1) or go(r + 1, c, i + 1)
              or go(r, c - 1, i + 1) or go(r - 1, c, i + 1))
        board[r][c] = word[i]
        return ok

    return any(go(r, c, 0) for r in range(R) for c in range(C))
```

</details>

## Tries

<a id="implement-trie-prefix-tree"></a>
### Implement Trie (Prefix Tree)

Store words so that prefix lookups are instant.

**Remember:** Words share their opening letters, like branches sharing a trunk. A flag marks where a word ends.

![Implement Trie (Prefix Tree), step by step](images/implement-trie-prefix-tree.gif)

Medium · O(word length) per operation · [LeetCode](https://leetcode.com/problems/implement-trie-prefix-tree/) · [Code file](solutions/implement-trie-prefix-tree.py)

<details><summary>Python solution</summary>

```python
class Trie:
    def __init__(self):
        self.root = {}

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["end"] = True

    def _walk(self, s):
        node = self.root
        for ch in s:
            if ch not in node:
                return None
            node = node[ch]
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and "end" in node

    def starts_with(self, prefix):
        return self._walk(prefix) is not None
```

</details>

<a id="design-add-and-search-words-data-structure"></a>
### Design Add and Search Words

Trie search where '.' matches any letter.

**Remember:** A dot means: try every branch at this level.

![Design Add and Search Words, step by step](images/design-add-and-search-words-data-structure.gif)

Medium · O(word length), or up to O(26^dots) with dots · [LeetCode](https://leetcode.com/problems/design-add-and-search-words-data-structure/) · [Code file](solutions/design-add-and-search-words-data-structure.py)

<details><summary>Python solution</summary>

```python
class WordDictionary:
    def __init__(self):
        self.root = {}

    def add_word(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["end"] = True

    def search(self, word):
        def go(node, i):
            if i == len(word):
                return "end" in node
            if word[i] == ".":
                return any(go(kid, i + 1) for ch, kid in node.items() if ch != "end")
            return word[i] in node and go(node[word[i]], i + 1)

        return go(self.root, 0)
```

</details>

<a id="word-search-ii"></a>
### Word Search II

Find every listed word hidden in a letter grid.

**Remember:** Walk the grid and the trie together. No branch in the trie means turn back now.

![Word Search II, step by step](images/word-search-ii.gif)

Hard · O(cells · 3^length) time, heavily pruned · [LeetCode](https://leetcode.com/problems/word-search-ii/) · [Code file](solutions/word-search-ii.py)

<details><summary>Python solution</summary>

```python
def find_words(board, words):
    root = {}
    for w in words:
        node = root
        for ch in w:
            node = node.setdefault(ch, {})
        node["word"] = w
    R, C, out = len(board), len(board[0]), []

    def go(r, c, node):
        if not (0 <= r < R and 0 <= c < C) or board[r][c] not in node:
            return
        ch, board[r][c] = board[r][c], "#"
        node = node[ch]
        if "word" in node:
            out.append(node.pop("word"))
        for dr, dc in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            go(r + dr, c + dc, node)
        board[r][c] = ch

    for r in range(R):
        for c in range(C):
            go(r, c, root)
    return out
```

</details>

## Graphs

<a id="number-of-islands"></a>
### Number of Islands

Count the separate patches of land.

**Remember:** Spot land, then flood the whole island so you never count it twice.

![Number of Islands, step by step](images/number-of-islands.gif)

Medium · O(rows · cols) time · [LeetCode](https://leetcode.com/problems/number-of-islands/) · [Code file](solutions/number-of-islands.py)

<details><summary>Python solution</summary>

```python
def num_islands(grid):
    R, C, count = len(grid), len(grid[0]), 0

    def sink(r, c):
        if 0 <= r < R and 0 <= c < C and grid[r][c] == "1":
            grid[r][c] = "0"
            sink(r + 1, c)
            sink(r - 1, c)
            sink(r, c + 1)
            sink(r, c - 1)

    for r in range(R):
        for c in range(C):
            if grid[r][c] == "1":
                count += 1
                sink(r, c)
    return count
```

</details>

<a id="clone-graph"></a>
### Clone Graph

Make a full copy of a connected graph.

**Remember:** Keep a phone book: original → copy. If the copy exists, reuse it; that stops endless loops.

![Clone Graph, step by step](images/clone-graph.gif)

Medium · O(nodes + edges) time · [LeetCode](https://leetcode.com/problems/clone-graph/) · [Code file](solutions/clone-graph.py)

<details><summary>Python solution</summary>

```python
def clone_graph(node):
    copy = {}

    def go(n):
        if n in copy:
            return copy[n]
        copy[n] = Node(n.val)
        for nb in n.neighbors:
            copy[n].neighbors.append(go(nb))
        return copy[n]

    return go(node) if node else None
```

</details>

<a id="pacific-atlantic-water-flow"></a>
### Pacific Atlantic Water Flow

Which cells can drain to both oceans?

**Remember:** Go backward: let each ocean climb uphill, then keep the cells both reached.

![Pacific Atlantic Water Flow, step by step](images/pacific-atlantic-water-flow.gif)

Medium · O(rows · cols) time · [LeetCode](https://leetcode.com/problems/pacific-atlantic-water-flow/) · [Code file](solutions/pacific-atlantic-water-flow.py)

<details><summary>Python solution</summary>

```python
def pacific_atlantic(h):
    R, C = len(h), len(h[0])

    def climb(starts):
        seen, stack = set(starts), list(starts)
        while stack:
            r, c = stack.pop()
            for x, y in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (0 <= x < R and 0 <= y < C and (x, y) not in seen
                        and h[x][y] >= h[r][c]):
                    seen.add((x, y))
                    stack.append((x, y))
        return seen

    pac = climb([(0, c) for c in range(C)] + [(r, 0) for r in range(R)])
    atl = climb([(R - 1, c) for c in range(C)] + [(r, C - 1) for r in range(R)])
    return sorted(pac & atl)
```

</details>

<a id="course-schedule"></a>
### Course Schedule

Can you finish all courses given their prerequisites?

**Remember:** Peel the onion: take any course with 0 prerequisites left. If you get stuck, there is a cycle.

![Course Schedule, step by step](images/course-schedule.gif)

Medium · O(courses + prerequisites) time · [LeetCode](https://leetcode.com/problems/course-schedule/) · [Code file](solutions/course-schedule.py)

<details><summary>Python solution</summary>

```python
def can_finish(n, prerequisites):
    need, unlocks = [0] * n, defaultdict(list)
    for course, before in prerequisites:
        need[course] += 1
        unlocks[before].append(course)
    q, done = deque(c for c in range(n) if need[c] == 0), 0
    while q:
        c = q.popleft()
        done += 1
        for nxt in unlocks[c]:
            need[nxt] -= 1
            if need[nxt] == 0:
                q.append(nxt)
    return done == n
```

</details>

<a id="graph-valid-tree"></a>
### Graph Valid Tree

Do these edges form one tree?

**Remember:** A tree has exactly n − 1 edges and no loop. A loop appears when an edge joins two friends already in one group.

![Graph Valid Tree, step by step](images/graph-valid-tree.gif)

Medium · Nearly O(n) time with union-find · [LeetCode](https://leetcode.com/problems/graph-valid-tree/) · [Code file](solutions/graph-valid-tree.py)

<details><summary>Python solution</summary>

```python
def valid_tree(n, edges):
    if len(edges) != n - 1:
        return False
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in edges:
        a, b = find(a), find(b)
        if a == b:
            return False
        parent[a] = b
    return True
```

</details>

<a id="number-of-connected-components-in-an-undirected-graph"></a>
### Number of Connected Components

How many separate clusters are there?

**Remember:** Start with n islands. Every edge that joins two different ones subtracts 1.

![Number of Connected Components, step by step](images/number-of-connected-components-in-an-undirected-graph.gif)

Medium · Nearly O(n + edges) time · [LeetCode](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/) · [Code file](solutions/number-of-connected-components-in-an-undirected-graph.py)

<details><summary>Python solution</summary>

```python
def count_components(n, edges):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for a, b in edges:
        a, b = find(a), find(b)
        if a != b:
            parent[a] = b
            n -= 1
    return n
```

</details>

## Advanced Graphs

<a id="alien-dictionary"></a>
### Alien Dictionary

Work out the alphabet order from a sorted word list.

**Remember:** Compare neighbors: the first different letter gives one arrow. Then peel the onion, as in Course Schedule.

![Alien Dictionary, step by step](images/alien-dictionary.gif)

Hard · O(total characters) time · [LeetCode](https://leetcode.com/problems/alien-dictionary/) · [Code file](solutions/alien-dictionary.py)

<details><summary>Python solution</summary>

```python
def alien_order(words):
    after = {ch: set() for w in words for ch in w}
    need = {ch: 0 for ch in after}
    for a, b in zip(words, words[1:]):
        for x, y in zip(a, b):
            if x != y:
                if y not in after[x]:
                    after[x].add(y)
                    need[y] += 1
                break
        else:
            if len(a) > len(b):
                return ""
    q, out = deque(c for c in need if need[c] == 0), []
    while q:
        x = q.popleft()
        out.append(x)
        for y in after[x]:
            need[y] -= 1
            if need[y] == 0:
                q.append(y)
    return "".join(out) if len(out) == len(need) else ""
```

</details>

