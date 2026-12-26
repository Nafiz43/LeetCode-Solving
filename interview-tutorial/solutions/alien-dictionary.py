"""Alien Dictionary (Hard)

Work out the alphabet order from a sorted word list.
Remember: Compare neighbors: the first different letter gives one arrow. Then peel the onion, as in Course Schedule.
Cost: O(total characters) time
"""
from collections import deque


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


if __name__ == "__main__":
    assert alien_order(['wrt','wrf','er','ett','rftt'])=='wertf'
    assert alien_order(['abc','ab'])==''
    assert alien_order(['z','x','z'])==''
    print("ok")
