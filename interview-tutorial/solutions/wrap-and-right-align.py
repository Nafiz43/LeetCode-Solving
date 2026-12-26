"""Wrap and Right-Align (Medium)

Fit words into lines of a fixed width, then push each line to the right with spaces.
Remember: Pack greedily: will the next word plus one space still fit? If not, close the line.
Cost: O(total characters) time
"""

def wrap_right(words, width):
    lines, line = [], ""
    for w in words:
        trial = w if not line else line + " " + w
        if len(trial) <= width:
            line = trial
        else:
            lines.append(line.rjust(width))
            line = w
    if line:
        lines.append(line.rjust(width))
    return lines


if __name__ == "__main__":
    assert wrap_right(['we','ship','code','to','prod'],8)==[' we ship',' code to','    prod']
    assert wrap_right([],5)==[]
    print("ok")
