"""Number of Connected Components (Medium)

How many separate clusters are there?
Remember: Start with n islands. Every edge that joins two different ones subtracts 1.
Cost: Nearly O(n + edges) time
"""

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


if __name__ == "__main__":
    assert count_components(6,[[0,1],[1,2],[0,2],[3,4]])==3
    print("ok")
