# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        stack = [(root, -float('inf'))]
        good = 0

        while stack:
            node, maxsofar = stack.pop()
            if maxsofar <= node.val:
                good += 1
            if node.left:
                stack.append((node.left, max(node.val, maxsofar)))                
            if node.right:
                stack.append((node.right, max(node.val, maxsofar)))
        
        return good 