# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def closestValue(self, root: Optional[TreeNode], target: float) -> int:
        res = []
        self.inorder(root, res)
        print(res)
        return self.binary_search(res, target)
        
    
    def binary_search(self, arr, target):
        
        # 1 2 3 4 5 6.      3.4
        # arr[mid] = 3, diff = 0.4
        left = 0
        right = len(arr) - 1
        
        closest = arr[0]
        
        while left <= right:
            mid = (left + right) // 2
            if abs(arr[mid] - target) < abs(closest - target):
                closest = arr[mid]
            if arr[mid] < target:
                left = mid + 1
            elif arr[mid] > target:
                right = mid - 1
            else:
                return arr[mid]
        
        return closest
    
    def inorder(self, node, res):
        if not node:
            return
        self.inorder(node.left, res)
        res.append(node.val)
        self.inorder(node.right, res)
        
    
        
            
        