class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m = len(board)
        n = len(board[0])

        queue = deque()
        safe = set()

        for i in range(m):
            for j in range(n):
                if board[i][j] == "O" and (i == 0 or i == m-1 or j == 0 or j == n - 1):
                    queue.append((i, j))
                    safe.add((i,j))
        
        seen = set()
        
        while queue:
            # print(queue)
            i, j = queue.popleft()
            seen.add((i, j))

            for dr, dc in [(1,0), (-1,0), (0,1), (0,-1)]:
                nr = i + dr
                nc = j + dc
                if 0 <= nr < m and 0 <=nc < n and (nr, nc) not in seen and board[nr][nc] == "O":
                    queue.append((nr,nc))
                    safe.add((nr,nc))
        # print(safe)
        for i in range(m):
            for j in range(n):
                if (i, j) not in safe and board[i][j] == "O":
                    board[i][j] = "X"
               