# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(node, left=-math.inf, right=math.inf):
            if not node:
                return True
            if node.val <= left or node.val >= right:
                return False
            return valid(node.right, node.val, right) and valid(node.left, left, node.val)

        return valid(root)
        '''
        if self.left.val < self.root.val and self.right.val > self.root.val


                    10
                8.      11
               4. 9.   5.   13
            2
        
        if node is leaf 
            return True
        
        if left < root val and right > root val 
            return True
        return False

        

        '''
        