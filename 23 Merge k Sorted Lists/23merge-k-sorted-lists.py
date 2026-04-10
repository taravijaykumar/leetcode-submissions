# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        
        def merge2Lists(list1, list2):
            dummy = res = ListNode(-1)
            
            while list1 and list2:
                if list1.val < list2.val:
                    res.next = list1
                    list1 = list1.next
                else:
                    res.next = list2
                    list2 = list2.next    
                res = res.next
            if list1:
                res.next = list1
            if list2:
                res.next = list2
            
            return dummy.next
        
        
        if not lists:
            return 
                
        while len(lists) > 1:
            merged = []
            
            for i in range(0, len(lists), 2):
                l1 = lists[i]
                l2 = lists[i+1] if i+1 < len(lists) else None
                merged.append(merge2Lists(l1, l2))
            
            lists = merged
        
        return lists[0]

        
            