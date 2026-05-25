# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        s1 = []
        s2 = []

        node = l1
        while node:
            s1.append(node.val)
            node = node.next

        node = l2
        while node:
            s2.append(node.val)
            node = node.next

        res = []

        carry = 0
        total = 0
        res = ListNode()

        while s1 or s2:
            v1 = s1.pop() if s1 else 0
            v2 = s2.pop() if s2 else 0

            total += v1 + v2 
            carry = total // 10 
            val = total % 10

            res.val = val
            head = ListNode(carry)
            head.next = res

            res = head
            total = carry        

        return res.next if carry == 0 else res
