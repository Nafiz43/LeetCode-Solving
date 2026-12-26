"""Valid Anagram (Easy)

Do two words use exactly the same letters?
Remember: A balance scale: s adds a weight, t removes it. All zeros means balanced.
Cost: O(n) time, O(1) space for a fixed alphabet
"""
from collections import defaultdict


def is_anagram(s, t):
    if len(s) != len(t):
        return False
    count = defaultdict(int)
    for a, b in zip(s, t):
        count[a] += 1
        count[b] -= 1
    return all(v == 0 for v in count.values())


if __name__ == "__main__":
    assert is_anagram('listen','silent')
    assert not is_anagram('rat','car')
    print("ok")
