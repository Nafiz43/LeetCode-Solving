"""Next Louder Song (Medium)

For each song, how many songs until a louder one plays? 0 if none.
Remember: A waiting line of songs with no answer yet. A loud song answers every quieter one at the end of the line.
Cost: O(n) time, O(n) space
"""

def next_louder(volume):
    out, waiting = [0] * len(volume), []
    for i, v in enumerate(volume):
        while waiting and volume[waiting[-1]] < v:
            j = waiting.pop()
            out[j] = i - j
        waiting.append(i)
    return out


if __name__ == "__main__":
    assert next_louder([6,4,3,5,8,7])==[4,2,1,1,0,0]
    assert next_louder([5,5])==[0,0]
    print("ok")
