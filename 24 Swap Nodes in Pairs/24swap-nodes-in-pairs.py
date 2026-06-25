class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        
        def helper(node):
            if not node or not node.next:
                return
            node.val, node.next.val = node.next.val, node.val
            helper(node.next.next)

        helper(head)
        return head
    
 