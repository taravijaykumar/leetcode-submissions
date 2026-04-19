class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        self.matrix = matrix
        self.dp = [[0] * (len(matrix[0])+1) for _ in range(len(matrix)+1)]
        
        if len(matrix) == 0 or len(matrix[0]) == 0:
            return
        for r in range(len(matrix)):
            for c in range(len(matrix[0])):
                self.dp[r+1][c+1] = self.dp[r+1][c] + self.dp[r][c+1] + matrix[r][c] - self.dp[r][c]
        
        # for i in self.dp:
        #     print(i)

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        total = self.dp[row2+1][col2+1] - self.dp[row1][col2+1] - self.dp[row2+1][col1] + self.dp[row1][col1]
        return total
        


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)