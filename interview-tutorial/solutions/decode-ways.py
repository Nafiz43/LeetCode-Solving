"""Decode Ways (Medium)

With A=1 … Z=26, how many ways can the digits be read?
Remember: Climbing Stairs with rules: a 1-step needs a digit 1–9, a 2-step needs 10–26.
Cost: O(n) time, O(1) space
"""

def num_decodings(s):
    two_back, last = 1, 1 if s[0] != "0" else 0
    for i in range(1, len(s)):
        now = 0
        if s[i] != "0":
            now += last
        if 10 <= int(s[i - 1 : i + 1]) <= 26:
            now += two_back
        two_back, last = last, now
    return last


if __name__ == "__main__":
    assert num_decodings('21263')==5
    assert num_decodings('06')==0
    assert num_decodings('10')==1
    print("ok")
