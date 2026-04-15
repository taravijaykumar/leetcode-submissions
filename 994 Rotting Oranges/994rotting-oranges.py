class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        minutes = 0

        queue = deque()
        fresh = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    queue.append((i, j))
                elif grid[i][j] == 1:
                    fresh += 1

        while queue and fresh > 0:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                
                for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
                    nr = r + dr
                    nc = c + dc
                    if not (0<=nr<m and 0<=nc<n):
                        continue
                    if grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        queue.append((nr,nc))
                        fresh -=1
                
            minutes += 1
        
        if fresh:
            return -1
            
        return minutes