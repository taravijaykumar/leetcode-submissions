from collections import defaultdict

class Solution:
    def solveSudoku(self, board):
        ROWS = defaultdict(set)
        COLS = defaultdict(set)
        BOXS = defaultdict(set)

        # initialize
        for r in range(9):
            for c in range(9):
                if board[r][c] != ".":
                    num = board[r][c]
                    ROWS[r].add(num)
                    COLS[c].add(num)
                    BOXS[(r // 3) * 3 + (c // 3)].add(num)

        def backtrack(r, c):
            if r == 9:
                return True
            
            if c == 9:
                return backtrack(r + 1, 0)

            if board[r][c] != ".":
                return backtrack(r, c + 1)

            box = (r // 3) * 3 + (c // 3)

            for num in map(str, range(1, 10)):
                if num in ROWS[r] or num in COLS[c] or num in BOXS[box]:
                    continue

                # place
                board[r][c] = num
                ROWS[r].add(num)
                COLS[c].add(num)
                BOXS[box].add(num)

                if backtrack(r, c + 1):
                    return True

                # undo
                board[r][c] = "."
                ROWS[r].remove(num)
                COLS[c].remove(num)
                BOXS[box].remove(num)

            return False

        backtrack(0, 0)