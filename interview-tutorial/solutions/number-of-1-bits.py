"""Number of 1 Bits (Easy)

How many 1s are in the binary form?
Remember: n & (n − 1) erases the lowest 1. Count how many erasures until 0.
Cost: O(number of 1s) time
"""

def hamming_weight(n):
    count = 0
    while n:
        n &= n - 1
        count += 1
    return count


if __name__ == "__main__":
    assert hamming_weight(44)==3
    print("ok")
