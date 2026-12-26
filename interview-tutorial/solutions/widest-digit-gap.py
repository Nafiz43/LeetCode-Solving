"""Widest Digit Gap (Easy)

For each number, take its largest digit minus its smallest. Return the number with the biggest gap (first one wins ties).
Remember: Turn the number into text and every digit becomes easy to reach. Use > (not ≥) to keep the first winner.
Cost: O(total digits) time
"""

def widest_digit_gap(nums):
    best, best_gap = None, -1
    for x in nums:
        digits = [int(ch) for ch in str(x)]
        gap = max(digits) - min(digits)
        if gap > best_gap:
            best, best_gap = x, gap
    return best


if __name__ == "__main__":
    assert widest_digit_gap([352,91,4418,80])==91
    assert widest_digit_gap([7])==7
    print("ok")
