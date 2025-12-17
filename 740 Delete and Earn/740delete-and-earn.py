class Solution:
    def deleteAndEarn(self, nums: List[int]) -> int:
        '''
        [2,2,3,3,3,4]
        {2: 2, 3: 3, 4: 1}
        
        maxpts[2] = 2 * count(2) + 4 * count(4) = 8
        maxpts[3] = 3 * count(3) = 9
        maxpts[4] = 4 * count(4) + 2 * count(2) = 8
        
        maxpts[n] = n * count(n) + n-2 * count(n-2)
        
        '''
        points = defaultdict(int)
        max_number = 0

        for num in nums:
            points[num] += num
            max_number = max(max_number, num)

        dp = [0] * (max_number + 1)
        dp[1] = points[1]

        for num in range(2, len(dp)):
            dp[num] = max(dp[num - 1], dp[num - 2] + points[num])
        
        
        return dp[max_number]