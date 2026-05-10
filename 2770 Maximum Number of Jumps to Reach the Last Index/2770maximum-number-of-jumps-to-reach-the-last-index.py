class Solution:
    # def maximumJumps(self, nums: List[int], target: int) -> int:
    #     @lru_cache
    #     def dfs(i):
    #         if i == len(nums) - 1:
    #             return 0
            
    #         max_jumps = -float('inf')
    #         for j in range(i+1, len(nums)):
    #             if -target <= nums[j] - nums[i] <= target:
    #                 jum = dfs(j)
    #                 if jum != - 1:
    #                     max_jumps = max(max_jumps, jum + 1)

    #         return max_jumps if max_jumps != -float('inf') else -1
            
    #     return dfs(0)
    def maximumJumps(self, nums: List[int], target: int) -> int:
        n = len(nums)
        dp = [-1] * n
        dp[0] = 0

        for i in range(n):
            if dp[i] == -1:
                continue
            for j in range(i + 1, n):
                if -target <= (nums[j] - nums[i]) <= target:
                    dp[j] = max(dp[j], dp[i] + 1)

        return dp[-1]