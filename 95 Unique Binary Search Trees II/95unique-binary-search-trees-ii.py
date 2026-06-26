# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def generateTrees(self, n: int) -> List[Optional[TreeNode]]:

        @lru_cache(None)
        def backtrack(l, r):
            if l > r: 
                return [None]
            
            nodes = []
            for i in range(l, r+1):
                for left in backtrack(l, i-1):
                    for right in backtrack(i+1, r):
                        node = TreeNode(i)
                        node.left = left
                        node.right = right
                        nodes.append(node)

            return nodes
            
        return backtrack(1, n)