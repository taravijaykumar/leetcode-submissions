# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        '''
        1 2 3 4 5
        0 1 2 3 4

        4 5 1 2 3
        3 4 0 1 2
        '''
        if not head:
            return 
        if not head.next or k == 0:
            return head
        

        tail = head
        n = 1
        while tail.next:
            tail = tail.next
            n += 1
        
        tail.next = head

        k = k % n
        
        i = 0
        node = head
        while i < n - k - 1:
            node = node.next
            i += 1
                
        new_head = node.next
        node.next = None

        return new_head
        # k =
