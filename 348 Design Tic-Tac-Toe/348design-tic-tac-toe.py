class TicTacToe:

    def __init__(self, n: int):
        self.rows = [0] * n
        self.cols = [0] * n
        self.diag = 0
        self.adiag = 0
        self.n = n

    def move(self, row: int, col: int, player: int) -> int:
        val = 1 if player == 1 else -1
        
        self.rows[row] += val
        self.cols[col] += val
        
        if row == col:
            self.diag += val
        
        if col == self.n - row - 1:
            self.adiag += val
        
        if abs(self.rows[row]) == self.n or \
           abs(self.cols[col]) == self.n or \
           abs(self.diag) == self.n or \
           abs(self.adiag) == self.n:
            return player
        
        return 0