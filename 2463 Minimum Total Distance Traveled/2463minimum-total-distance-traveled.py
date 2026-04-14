class Solution:
    def minimumTotalDistance(self, robots, factories):
        robots.sort()
        factories.sort()

        n = len(robots)
        m = len(factories)

        INF = float('inf')
        dp = [[INF] * (m + 1) for _ in range(n + 1)]
        dp[0][0] = 0

        for j in range(1, m + 1):
            pos, cap = factories[j - 1]

            for i in range(0, n + 1):
                # case: don't use this factory
                dp[i][j] = dp[i][j - 1]

                # try assigning k robots
                cost = 0
                for k in range(1, min(cap, i) + 1):
                    cost += abs(robots[i - k] - pos)
                    dp[i][j] = min(
                        dp[i][j],
                        dp[i - k][j - 1] + cost
                    )

        return dp[n][m]