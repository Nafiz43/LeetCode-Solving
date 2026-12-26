"""Palindromic Substrings (Medium)

Count every stretch that is a palindrome.
Remember: Same ripples as before, but each successful ring counts as 1.
Cost: O(n²) time, O(1) space
"""

def count_substrings(s):
    count = 0
    for i in range(len(s)):
        for l, r in ((i, i), (i, i + 1)):
            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 1
                l, r = l - 1, r + 1
    return count


if __name__ == "__main__":
    assert count_substrings('abba')==6
    print("ok")
