class Solution:
    def maxNonDecreasingLength(self, nums1: List[int], nums2: List[int]) -> int:
        '''
        nums1 = [2,3,1]
        nums2 = [1,2,1]

        nums3 = [n1 or n2, n1 or n2...]
        res = 1+
        '''

        res = dp1 = dp2 = 1

        for i in range(1,len(nums1)):
            t11 = dp1 + 1 if nums1[i-1] <= nums1[i] else 1
            t12 = dp1 + 1 if nums1[i-1] <= nums2[i] else 1
            t21 = dp2 + 1 if nums2[i-1] <= nums1[i] else 1
            t22 = dp2 + 1 if nums2[i-1] <= nums2[i] else 1

            dp1 = max(t11,t21)
            dp2 = max(t12,t22)

            res  = max(res,dp1,dp2)
        return res
        
        