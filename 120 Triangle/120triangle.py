class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        @lru_cache()
        def dfs(row, col):
            total = triangle[row][col]

            if row < len(triangle) - 1:
                total += min(dfs(row+1, col), dfs(row+1, col+1))
            
            return total
        
        return dfs(0,0)