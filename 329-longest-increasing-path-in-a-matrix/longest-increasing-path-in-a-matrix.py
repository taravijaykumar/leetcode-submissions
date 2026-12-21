from functools import cache

class Solution:
    def longestIncreasingPath(self, matrix: list[list[int]]) -> int:
        M, N = len(matrix), len(matrix[0])

        @cache
        def dfs(r, c):
            longest = 1

            for dr, dc in [(-1,0), (1,0), (0,1), (0,-1)]:
                nr, nc = r + dr, c + dc

                if (0 <= nr < M and 0 <= nc < N
                    and matrix[nr][nc] > matrix[r][c]):
                    longest = max(longest, 1 + dfs(nr, nc))

            return longest

        return max(dfs(r, c) for r in range(M) for c in range(N))