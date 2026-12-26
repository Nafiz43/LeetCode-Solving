"""Valid Parentheses (Easy)

Is every bracket closed by the right type, in the right order?
Remember: A stack of plates: a closer must match the plate on top.
Cost: O(n) time, O(n) space
"""

def is_valid(s):
    pairs, stack = {")": "(", "]": "[", "}": "{"}, []
    for ch in s:
        if ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            stack.append(ch)
    return not stack


if __name__ == "__main__":
    assert is_valid('{[]()}')
    assert not is_valid('(]')
    assert not is_valid('(')
    print("ok")
