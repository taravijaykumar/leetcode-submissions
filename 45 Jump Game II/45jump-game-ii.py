class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        ans = math.inf
        @lru_cache(None)
        def dp(pos):
            nonlocal ans
            if pos==0: return 0
            for p in range(pos):
                if nums[p]>=pos-p:
                    ans = min(ans, dp(p))
            return ans+1
        return dp(n-1)