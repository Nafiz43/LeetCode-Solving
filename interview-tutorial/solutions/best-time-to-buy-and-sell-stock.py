"""Best Time to Buy and Sell Stock (Easy)

Buy once, sell later: what is the biggest profit?
Remember: Remember the cheapest day so far and ask: what if I sold today?
Cost: O(n) time, O(1) space
"""

def max_profit(prices):
    low, best = prices[0], 0
    for p in prices:
        low = min(low, p)
        best = max(best, p - low)
    return best


if __name__ == "__main__":
    assert max_profit([7,2,5,3,8,4])==6
    print("ok")
