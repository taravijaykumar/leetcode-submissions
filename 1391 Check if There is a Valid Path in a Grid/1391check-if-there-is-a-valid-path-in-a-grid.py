from collections import deque

class Solution:
    def hasValidPath(self, grid):
        m, n = len(grid), len(grid[0])
        
        directions = {
            1: [(0,-1), (0,1)],
            2: [(-1,0), (1,0)],
            3: [(0,-1), (1,0)],
            4: [(0,1), (1,0)],
            5: [(0,-1), (-1,0)],
            6: [(0,1), (-1,0)]
        }
        
        visited = set()
        queue = deque([(0,0)])
        visited.add((0,0))
        
        while queue:
            r, c = queue.popleft()
            
            if (r, c) == (m-1, n-1):
                return True
            
            for dr, dc in directions[grid[r][c]]:
                nr, nc = r + dr, c + dc
                
                if not (0 <= nr < m and 0 <= nc < n):
                    continue
                
                if (nr, nc) in visited:
                    continue
                
                # check if neighbor connects back
                if (-dr, -dc) in directions[grid[nr][nc]]:
                    visited.add((nr, nc))
                    queue.append((nr, nc))
        
        return False