"""Design Add and Search Words (Medium)

Trie search where '.' matches any letter.
Remember: A dot means: try every branch at this level.
Cost: O(word length), or up to O(26^dots) with dots
"""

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


if __name__ == "__main__":
    assert (lambda t:(t.add_word('bad'),t.add_word('dog'),t.add_word('mad'),t.search('.og'),t.search('b..'),t.search('pad'),t.search('b.'))[3:])(WordDictionary())==(True,True,False,False)
    print("ok")
