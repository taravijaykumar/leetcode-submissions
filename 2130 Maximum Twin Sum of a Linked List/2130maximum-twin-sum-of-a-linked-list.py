# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        
        nodes = []
        while head:
            nodes.append(head.val)
            head = head.next
        
        maxi = -float('inf')

        for i in range(len(nodes)):
            maxi = max(maxi, nodes[i] + nodes[len(nodes) - 1 - i])
        
        return maxi