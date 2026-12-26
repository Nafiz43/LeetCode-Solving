"""Encode and Decode Strings (Medium)

Turn a list of strings into one string and back again.
Remember: Like a parcel label: write the length, then #, then the contents.
Cost: O(total characters) time
"""

def encode(words):
    return "".join(f"{len(w)}#{w}" for w in words)

def decode(s):
    out, i = [], 0
    while i < len(s):
        j = s.index("#", i)
        n = int(s[i:j])
        out.append(s[j + 1 : j + 1 + n])
        i = j + 1 + n
    return out


if __name__ == "__main__":
    assert encode(['meta','a#','ok'])=='4#meta2#a#2#ok'
    assert decode(encode(['meta','a#','','ok']))==['meta','a#','','ok']
    print("ok")
