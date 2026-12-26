"""Newer App Version (Medium)

Which version is newer: '2.10.1' or '2.9'? Missing parts count as 0.
Remember: Split on dots and compare as numbers. As text, '10' looks smaller than '9'.
Cost: O(length) time
"""

def newer(a, b):
    x = [int(p) for p in a.split(".")]
    y = [int(p) for p in b.split(".")]
    size = max(len(x), len(y))
    x += [0] * (size - len(x))
    y += [0] * (size - len(y))
    if x == y:
        return "same"
    return a if x > y else b


if __name__ == "__main__":
    assert newer('2.10.1','2.9')=='2.10.1'
    assert newer('1.0','1')=='same'
    assert newer('1.2','1.2.1')=='1.2.1'
    print("ok")
