class Solution:
    def furthestDistanceFromOrigin(self, moves: str) -> int:
        return abs(moves.count("R") - moves.count("L")) + moves.count("_")

# class Solution:
#     def furthestDistanceFromOrigin(self, moves: str) -> int:
#         def dfs(i, dist):
#             if i == len(moves):
#                 return abs(dist)

#             if moves[i] == "L":
#                 return dfs(i + 1, dist - 1)
#             elif moves[i] == "R":
#                 return dfs(i + 1, dist + 1)
#             else:  # "_"
#                 left = dfs(i + 1, dist - 1)
#                 right = dfs(i + 1, dist + 1)
#                 return max(left, right)

#         return dfs(0, 0)