"""Group Anagrams (Medium)

Put words made of the same letters into the same group.
Remember: Sort the letters: anagrams all get the same name tag.
Cost: O(n · k log k) time for n words of length k
"""
from collections import defaultdict


def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        groups["".join(sorted(w))].append(w)
    return list(groups.values())


if __name__ == "__main__":
    assert group_anagrams(['eat','tan','tea','ate','nat','bat'])==[['eat','tea','ate'],['tan','nat'],['bat']]
    print("ok")
