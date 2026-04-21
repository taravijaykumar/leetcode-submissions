class Solution:
    def minimumDeleteSum(self, s1: str, s2: str) -> int:
        dp = {}

        def dfs(i, j):
            if (i, j) in dp:
                return dp[(i,j)]
            if i<0 and j<0:
                return 0

            if i < 0:
                dp[(i,j)] = ord(s2[j]) + dfs(i, j-1)
                return dp[(i,j)]
            
            if j < 0:
                dp[(i,j)] = ord(s1[i]) + dfs(i-1, j)
                return dp[(i,j)]
            
            if s1[i] == s2[j]:
                dp[(i,j)] = dfs(i-1, j-1)
            else:
                dp[(i,j)] =  min(
                    ord(s1[i]) + dfs(i-1, j),
                    ord(s2[j]) + dfs(i, j-1)
                )
            return dp[(i,j)]

        return dfs(len(s1)-1, len(s2)-1)
        