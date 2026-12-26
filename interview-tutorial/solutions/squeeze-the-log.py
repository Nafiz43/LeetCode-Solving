"""Squeeze the Log (Easy)

Shorten repeated letters: 'aaabccdd' becomes 'a3bc2d2'. A single letter gets no number.
Remember: Run a finger to the end of each streak, write it down, then jump there.
Cost: O(n) time
"""

def squeeze(s):
    out, i = [], 0
    while i < len(s):
        j = i
        while j < len(s) and s[j] == s[i]:
            j += 1
        out.append(s[i] + (str(j - i) if j - i > 1 else ""))
        i = j
    return "".join(out)


if __name__ == "__main__":
    assert squeeze('aaabccdd')=='a3bc2d2'
    assert squeeze('')==''
    assert squeeze('z'*12)=='z12'
    print("ok")
