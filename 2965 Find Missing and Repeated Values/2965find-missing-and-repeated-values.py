class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        n = len(grid)
        counts = defaultdict(int)
        
        for i in range(n):
            for j in range(n):
                counts[grid[i][j]] += 1
        
        ans = [0,0]
        for num in range(1, n*n + 1):
            if num not in counts:
                ans[1] = num
            elif counts[num] == 2:
                ans[0] = num
        
        return ans