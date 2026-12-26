"""Longest Palindromic Substring (Medium)

Find the longest stretch that reads the same both ways.
Remember: Drop a pebble at each center and let the ripple grow while both sides match.
Cost: O(n²) time, O(1) space
"""

def longest_palindrome(s):
    best = ""
    for i in range(len(s)):
        for l, r in ((i, i), (i, i + 1)):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l, r = l - 1, r + 1
            if r - l - 1 > len(best):
                best = s[l + 1 : r]
    return best


if __name__ == "__main__":
    assert longest_palindrome('babxab')=='bab'
    assert longest_palindrome('abba')=='abba'
    assert longest_palindrome('xracecar')=='racecar'
    print("ok")
