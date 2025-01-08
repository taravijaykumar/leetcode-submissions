# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

'''
        3
    9       20
null null  15  7
'''
class Solution:
    def verticalOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        columns = defaultdict(list)
        queue = deque([(root , 0)])


        while queue:
            node, column = queue.popleft()
            
            if node:
                columns[column].append(node.val)
                queue.append((node.left, column-1))
                queue.append((node.right, column+1))
        
        return [columns[c] for c in sorted(columns.keys())]

        print(columns)
            
            
        