"""Sum of Two Integers (Medium)

Add two numbers without + or −.
Remember: XOR adds without carrying. AND finds the carries. Shift them left and repeat.
Cost: O(32) time
"""

def get_sum(a, b):
    mask = 0xFFFFFFFF
    while b:
        a, b = (a ^ b) & mask, ((a & b) << 1) & mask
    return a if a < 0x80000000 else ~(a ^ mask)


if __name__ == "__main__":
    assert get_sum(6,7)==13
    assert get_sum(-2,3)==1
    assert get_sum(-5,-7)==-12
    print("ok")
