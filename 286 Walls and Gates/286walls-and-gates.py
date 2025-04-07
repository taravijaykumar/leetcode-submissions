class Solution:
    def wallsAndGates(self, rooms: List[List[int]]) -> None:
        """
        Do not return anything, modify rooms in-place instead.
        """
        m = len(rooms)
        n = len(rooms[0])
        
        queue = collections.deque()
        dirs = [(-1,0), (1,0), (0,1), (0,-1)]
        
        for i in range(m):
            for j in range(n):
                if rooms[i][j] == 0:
                    queue.append((i,j))

        
        while queue:
            row, col = queue.popleft()
            for dr, dc in dirs:
                nextrow, nextcol = row + dr, col + dc
                if nextrow < 0 or nextcol < 0 or nextrow == m or nextcol == n or rooms[nextrow][nextcol] != 2147483647:
                    continue
                rooms[nextrow][nextcol] = rooms[row][col] + 1
                queue.append((nextrow, nextcol))
            
            
            
            
        