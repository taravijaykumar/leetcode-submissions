class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        m, n = len(matrix), len(matrix[0])

        '''
        
        dp(0,0) dp(0,1) dp(1,) = 0 if val is 0 else 1

        dp(i,j) = 0 if val is 0 in all cases
        dp(i, j)=min(dp(i−1, j), dp(i−1, j−1), dp(i, j−1)) + 1

        00 01 02 03 04     0n
        10
        20
        30
        40


        4m

        '''

        dp = [[0] * n for _ in range(m)]

        max_sq = 0
        

        for i in range(n):
            if matrix[0][i] == "0":
                dp[0][i] = 0
            else:
                dp[0][i] = 1
                max_sq = 1
        for j in range(m):
            if matrix[j][0] == "0":
                dp[j][0] = 0 
            else:
                dp[j][0] = 1
                max_sq = 1

        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == "0":
                    dp[i][j] = 0
                else:
                    dp[i][j] = min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1]) + 1    
                max_sq = max(max_sq, dp[i][j])
        
        print(dp)
        return max_sq ** 2
        