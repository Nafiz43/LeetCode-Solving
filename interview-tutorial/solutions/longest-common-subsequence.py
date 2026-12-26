"""Longest Common Subsequence (Medium)

Longest shared letter sequence, gaps allowed.
Remember: Match: step diagonally and add 1. No match: copy the better neighbor.
Cost: O(n · m) time
"""

def longest_common_subsequence(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[-1][-1]


if __name__ == "__main__":
    assert longest_common_subsequence('cape','cope')==3
    assert longest_common_subsequence('bat','boat')==3
    print("ok")
