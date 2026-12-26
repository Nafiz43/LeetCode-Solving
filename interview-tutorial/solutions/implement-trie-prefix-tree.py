"""Implement Trie (Prefix Tree) (Medium)

Store words so that prefix lookups are instant.
Remember: Words share their opening letters, like branches sharing a trunk. A flag marks where a word ends.
Cost: O(word length) per operation
"""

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


if __name__ == "__main__":
    assert (lambda t:(t.insert('car'),t.insert('cat'),t.insert('do'),t.search('ca'),t.starts_with('ca'),t.search('cat'))[3:])(Trie())==(False,True,True)
    print("ok")
