class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        nums1count = Counter(nums1)
        n1 = len(nums1count)
        
        nums2count = Counter(nums2)
        n2 = len(nums2count)
        
        res = []
        
        if n1 > n2:
            numscount = nums2count
        else:
            numscount = nums1count
            
        for key, value in numscount.items():
            res.extend(min(nums1count.get(key, 0), nums2count.get(key, 0)) * [key])
            
        return res
        
        