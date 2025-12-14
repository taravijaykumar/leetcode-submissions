class Solution:
    def minKnightMoves(self, x: int, y: int) -> int:
        '''
        +2, +1
        +2, -1
        +1, +2
        +1, -2

        -2, +1
        -2, -1
        -1, +2
        -1, -2
       



        '''
        def calculate(row, col):
            neighbors = [(row+2,col+1), (row+2,col-1), (row+1,col+2), (row+1,col-2), \
                         (row-2,col+1), (row-2,col-1), (row-1,col+2), (row-1,col-2)]

            return neighbors


        queue = deque()
        queue.append((0,0,0))
        visited = set()

        
        while queue: 
            row, col, moves = queue.popleft()
            visited.add((row,col))

            if row == x and col == y:
                return moves

            neighbors = calculate(row,col)
            for neighbor in neighbors:
                if neighbor not in visited:
                    queue.append((neighbor[0], neighbor[1], moves + 1))
                    visited.add((neighbor[0],neighbor[1]))
            
        return moves 
        