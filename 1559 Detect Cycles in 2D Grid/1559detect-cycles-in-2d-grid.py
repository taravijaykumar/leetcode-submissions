class Solution:
    def containsCycle(self, grid: List[List[str]]) -> bool:
        m, n = len(grid), len(grid[0])
        visited = set()
        
        def dfs(r, c):
            stack = [(r, c, -1, -1)]  # (row, col, parent_row, parent_col)
            val = grid[r][c]
            
            while stack:
                row, col, pr, pc = stack.pop()
                
                if (row, col) in visited:
                    return True
                
                visited.add((row, col))
                
                for dr, dc in [(0,1), (0,-1), (1,0), (-1,0)]:
                    nr, nc = row + dr, col + dc
                    
                    if not (0 <= nr < m and 0 <= nc < n):
                        continue
                    
                    if grid[nr][nc] != val:
                        continue
                    
                    # skip parent
                    if nr == pr and nc == pc:
                        continue
                    
                    stack.append((nr, nc, row, col))
            
            return False
        
        for i in range(m):
            for j in range(n):
                if (i, j) not in visited:
                    if dfs(i, j):
                        return True
        
        return False