class Solution:
    def minDifficulty(self, jobDifficulty, d):
        n = len(jobDifficulty)
        if n < d:
            return -1

        memo = {}

        def dp(i, day):
            if (i, day) in memo:
                return memo[(i, day)]

            if day == d:
                return max(jobDifficulty[i:])

            res = float('inf')
            max_today = 0

            # ensure enough jobs left for remaining days
            for j in range(i, n - (d - day)):
                max_today = max(max_today, jobDifficulty[j])
                res = min(res, max_today + dp(j + 1, day + 1))

            memo[(i, day)] = res
            return res

        return dp(0, 1)
