"""Missing Number (Easy)

0 to n with one number missing: which one?
Remember: XOR cancels twins. Mix all indexes with all values; only the missing one has no twin.
Cost: O(n) time, O(1) space
"""

def missing_number(nums):
    out = len(nums)
    for i, x in enumerate(nums):
        out ^= i ^ x
    return out


if __name__ == "__main__":
    assert missing_number([3,0,1,4])==2
    print("ok")
