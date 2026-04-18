class Solution:
    def numEnclaves(self, grid: List[List[int]]) -> int:
        queue = deque()
        m, n = len(grid), len(grid[0])

        for i in range(m):
            for j in range(n):
                if (i == 0 or i == m - 1 or j == 0 or j == n - 1) and grid[i][j] == 1:
                    queue.append((i, j))
                    grid[i][j] = 0
        
        while queue:
            r, c = queue.popleft()

            for dr, dc in [(-1,0), (1,0), (0,1), (0,-1)]:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                    queue.append((nr,nc))
                    grid[nr][nc] = 0
        
        ans = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    ans += 1
        return ans
                    
