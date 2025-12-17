class Solution:
    def maximumScore(self, nums, multipliers):
        n = len(nums)
        m = len(multipliers)
        memo = {}

        def dp(op, left, right):
            if op == m:
                return 0

            if (op, left, right) in memo:
                return memo[(op, left, right)]

            take_left = nums[left] * multipliers[op] + dp(op + 1, left + 1, right)
            take_right = nums[right] * multipliers[op] + dp(op + 1, left, right - 1)

            memo[(op, left, right)] = max(take_left, take_right)
            return memo[(op, left, right)]

        res= dp(0, 0, n - 1)
        return res