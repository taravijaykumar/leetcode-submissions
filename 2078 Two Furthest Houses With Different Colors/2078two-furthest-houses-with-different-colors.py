# class Solution:
#     def maxDistance(self, colors: List[int]) -> int:
#         max_dist = -1
#         for i in range(len(colors)):
#             for j in range(i+1, len(colors)):
#                 if colors[i] != colors[j]:
#                     max_dist = max(max_dist, j - i)
#         return max_dist

class Solution:
    def maxDistance(self, colors: list[int]) -> int:
        n = len(colors)
        ans = 0

        for i in range(n):
            if colors[i] != colors[0]:
                ans = max(ans, i)

            if colors[i] != colors[-1]:
                ans = max(ans, n-1-i)

        return ans