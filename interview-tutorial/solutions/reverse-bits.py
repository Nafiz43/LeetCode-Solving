"""Reverse Bits (Easy)

Mirror the 32 bits of a number.
Remember: Conveyor belt: take the last bit off n, push it onto the end of the result.
Cost: O(32) time
"""

def reverse_bits(n):
    out = 0
    for _ in range(32):
        out = (out << 1) | (n & 1)
        n >>= 1
    return out


if __name__ == "__main__":
    assert reverse_bits(0b1101)==0b1011<<28
    print("ok")
