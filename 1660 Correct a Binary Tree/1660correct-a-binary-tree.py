# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def correctBinaryTree(self, root: TreeNode) -> TreeNode:
        
        queue = deque([(root, None)])
        parent = None

        while queue:
            seen = set()

            for _ in range(len(queue)):
                node, parent = queue.popleft()

                if node.right in seen:
                    if parent.left == node:
                        parent.left = None
                    else:
                        parent.right = None
                    return root
                
                seen.add(node)

                if node.right:
                    queue.append((node.right, node))
                if node.left:
                    queue.append((node.left, node))
