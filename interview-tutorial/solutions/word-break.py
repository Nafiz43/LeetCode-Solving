"""Word Break (Medium)

Can the text be cut into dictionary words?
Remember: Stepping stones: position i is reachable if a word lands on it from a reachable stone.
Cost: O(n · total word length) time
"""

def word_break(s, words):
    ok = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        for w in words:
            if i >= len(w) and ok[i - len(w)] and s[i - len(w) : i] == w:
                ok[i] = True
                break
    return ok[-1]


if __name__ == "__main__":
    assert word_break('catsand',['cat','cats','and'])
    assert not word_break('catsan',['cats','and'])
    print("ok")
