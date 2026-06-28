class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        '''
        [1,100,1,1,1,100,1,1,100,1]
         0 1   2 3 4 5.  6 7 8.  9
        
        dp[0] = cost[0] = 0
        dp[1] = cost[1] = 0
        dp[2] = min(cost[0] for jump, cost[1]) = 1
        dp[3] = min(dp[i-2] + cost[]) = 2
        dp[4] = 3
        dp[5] = 3 dp[i-2] + cost[i-2] , dp[i-1] + cost[i-1]
        dp[6]
        dp[7] = 4
        dp[8]
        dp[9] = 6
    
        '''
        
        dp = [0] * (len(cost) + 1)
        dp[0] = dp[1] = 0
        
        for i in range(2, len(cost) + 1):
            dp[i] = min(dp[i-2] + cost[i-2], dp[i-1] + cost[i-1])
        print(dp)
        return dp[-1]
        
        
        
        