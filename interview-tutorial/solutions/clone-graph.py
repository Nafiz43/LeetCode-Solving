"""Clone Graph (Medium)

Make a full copy of a connected graph.
Remember: Keep a phone book: original → copy. If the copy exists, reuse it; that stops endless loops.
Cost: O(nodes + edges) time
"""
from helpers import Node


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


if __name__ == "__main__":
    assert (lambda a,b:(a.neighbors.append(b),b.neighbors.append(a),clone_graph(a))[2].neighbors[0].neighbors[0].val)(Node(1),Node(2))==1
    print("ok")
