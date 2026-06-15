# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        prefix = {0: 1}

        def dfs(node, curr):
            if not node:
                return 0

            curr += node.val

            paths = prefix.get(curr - targetSum, 0)

            prefix[curr] = prefix.get(curr, 0) + 1

            paths += dfs(node.left, curr)
            paths += dfs(node.right, curr)

            prefix[curr] -= 1

            return paths

        return dfs(root, 0)