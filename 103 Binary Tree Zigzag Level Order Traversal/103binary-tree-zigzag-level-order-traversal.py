# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        '''
                1
             2.    3
           4.  5. 6. 7 
          8 9. 1011 1213 1415
        
        1 32 4567 15,14,13...
        
        
        '''
        if not root:
            return []
        
        queue = deque([root])
        res = []
        left_to_right = True

        while queue:
            lev = deque()
            for _ in range(len(queue)):
                node = queue.popleft()
            
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
                
                if left_to_right:
                    lev.append(node.val)
                else:
                    lev.appendleft(node.val)

            res.append(list(lev))
            left_to_right = not left_to_right
                
        return res
        