"""Clear Full Rows (Medium)

Remove every completely filled row. The rows above fall down, and empty rows fill the top.
Remember: Don't move cells. Keep the rows that survive, then stack empty rows on top.
Cost: O(rows · cols) time
"""

def clear_full_rows(grid):
    cols = len(grid[0])
    keep = [row for row in grid if "." in row]
    cleared = len(grid) - len(keep)
    return ["." * cols] * cleared + keep


if __name__ == "__main__":
    assert clear_full_rows(['..#.','####','#.##','####'])==['....','....','..#.','#.##']
    assert clear_full_rows(['#'])==['.']
    print("ok")
