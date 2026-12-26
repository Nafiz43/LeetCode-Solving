"""Graph Valid Tree (Medium)

Do these edges form one tree?
Remember: A tree has exactly n − 1 edges and no loop. A loop appears when an edge joins two friends already in one group.
Cost: Nearly O(n) time with union-find
"""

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


if __name__ == "__main__":
    assert valid_tree(5,[[0,1],[0,2],[0,3],[1,4]])
    assert not valid_tree(5,[[0,1],[1,2],[2,0],[3,4]])
    print("ok")
