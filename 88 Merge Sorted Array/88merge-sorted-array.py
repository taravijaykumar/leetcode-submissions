class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        
         1 2 3 3 3 5
           p1 p
         
         2 3 5
         p2
        """
        p1 = m - 1
        p2 = n - 1
        
        for p in range(m + n - 1, -1, -1):
            if p2 < 0:
                break
            if p1 < 0 or nums2[p2] > nums1[p1]:
                nums1[p] = nums2[p2]
                p2 -= 1
            else:
                nums1[p] = nums1[p1]
                p1 -= 1