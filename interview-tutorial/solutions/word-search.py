"""Word Search (Medium)

Can you trace the word through neighboring cells?
Remember: Walk letter by letter, dropping breadcrumbs. Pick them up when you back out.
Cost: O(rows · cols · 3^length) time
"""

def exist(board, word):
    R, C = len(board), len(board[0])

    def go(r, c, i):
        if i == len(word):
            return True
        if not (0 <= r < R and 0 <= c < C) or board[r][c] != word[i]:
            return False
        board[r][c] = "#"
        ok = (go(r, c + 1, i + 1) or go(r + 1, c, i + 1)
              or go(r, c - 1, i + 1) or go(r - 1, c, i + 1))
        board[r][c] = word[i]
        return ok

    return any(go(r, c, 0) for r in range(R) for c in range(C))


if __name__ == "__main__":
    assert exist([list('CAT'),list('XSA'),list('CAR')],'CARS')==False
    assert exist([list('CAPE'),list('OSRT'),list('DASX')],'CARS')==False
    assert exist([list('CAPE'),list('CART'),list('DESX')],'CARS')
    print("ok")
