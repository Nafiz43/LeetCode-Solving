"""Low Battery Alerts (Easy)

A phone logs its battery level. Count how many times it drops from 20 or more to below 20.
Remember: Compare each value with the one before it. An alert is a crossing, not a low value.
Cost: O(n) time, O(1) space
"""

def low_battery_alerts(levels):
    alerts = 0
    for before, now in zip(levels, levels[1:]):
        if before >= 20 and now < 20:
            alerts += 1
    return alerts


if __name__ == "__main__":
    assert low_battery_alerts([50,19,12,35,20,8])==2
    assert low_battery_alerts([])==0
    assert low_battery_alerts([5])==0
    print("ok")
