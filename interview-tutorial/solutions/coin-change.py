"""Coin Change (Medium)

Fewest coins that make the amount.
Remember: To pay a, put down one coin c, then look up the best answer for a − c.
Cost: O(amount · coins) time
"""

def coin_change(coins, amount):
    best = [0] + [float("inf")] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                best[a] = min(best[a], best[a - c] + 1)
    return best[amount] if best[amount] < float("inf") else -1


if __name__ == "__main__":
    assert coin_change([1,3,4],6)==2
    assert coin_change([2],3)==-1
    print("ok")
