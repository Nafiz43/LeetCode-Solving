"""Valid Palindrome (Easy)

Does the text read the same both ways, ignoring punctuation and case?
Remember: Two people walk in from both ends and compare letters.
Cost: O(n) time, O(1) space
"""

def is_palindrome(s):
    l, r = 0, len(s) - 1
    while l < r:
        if not s[l].isalnum():
            l += 1
        elif not s[r].isalnum():
            r -= 1
        elif s[l].lower() != s[r].lower():
            return False
        else:
            l, r = l + 1, r - 1
    return True


if __name__ == "__main__":
    assert is_palindrome('No, it is on')==False
    assert is_palindrome('Step, pets')
    print("ok")
