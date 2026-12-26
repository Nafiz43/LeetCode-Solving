"""Counting Bits (Easy)

Number of 1s for every value from 0 to n.
Remember: Chop off the last bit: i has the same 1s as i // 2, plus that last bit.
Cost: O(n) time
"""

def count_bits(n):
    bits = [0] * (n + 1)
    for i in range(1, n + 1):
        bits[i] = bits[i >> 1] + (i & 1)
    return bits


if __name__ == "__main__":
    assert count_bits(7)==[0,1,1,2,1,2,2,3]
    print("ok")
