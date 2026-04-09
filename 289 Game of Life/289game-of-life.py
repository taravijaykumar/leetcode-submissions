class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m = len(board)
        n = len(board[0])
        
        offsets = [ (1, 0), (0,1), (1,1), (-1,-1), (-1,0), (0,-1), (1,-1), (-1,1)]

        copy_board = [[board[row][col] for col in range(n)] for row in range(m)]
        
        for row in range(m):
            for col in range(n):
                live_neighs = 0

                for dr, dc in offsets:
                    new_row = row + dr
                    new_col = col + dc
                    
                    if not (0 <= new_row < m) or not (0 <= new_col < n):
                        continue
                    
                    if copy_board[new_row][new_col] == 1:
                        live_neighs += 1
                
                if copy_board[row][col] == 1 and (live_neighs < 2 or live_neighs > 3):
                    board[row][col] = 0
                
                if copy_board[row][col] == 0 and (live_neighs == 3):
                    board[row][col] = 1

                    