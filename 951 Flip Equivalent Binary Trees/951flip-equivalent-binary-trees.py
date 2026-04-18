class Solution:
    def flipEquiv(self, root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        def equal(r1, r2):
            if not r1 and not r2:
                return True
            if not r1 or not r2:
                return False
            if r1.val != r2.val:
                return False

            return (
                (equal(r1.left, r2.left) and equal(r1.right, r2.right)) or
                (equal(r1.left, r2.right) and equal(r1.right, r2.left))
            )

        return equal(root1, root2)