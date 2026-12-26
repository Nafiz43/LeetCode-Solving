"""Word Search II (Hard)

Find every listed word hidden in a letter grid.
Remember: Walk the grid and the trie together. No branch in the trie means turn back now.
Cost: O(cells · 3^length) time, heavily pruned
"""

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


if __name__ == "__main__":
    assert sorted(find_words([list('OAT'),list('XTE'),list('PEA')],['oat','OAT','TEA','DOG']))==['OAT','TEA']
    print("ok")
