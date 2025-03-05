# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        maxSum = -float("inf")

        def gainfromsub(node):
            nonlocal maxSum

            if not node:
                return 0
            
            left = max(gainfromsub(node.left), 0)
            right = max(gainfromsub(node.right), 0)

            maxSum = max(maxSum, left + right + node.val)

            return max(left + node.val, right + node.val)
        
        gainfromsub(root)
        return maxSum
            
        