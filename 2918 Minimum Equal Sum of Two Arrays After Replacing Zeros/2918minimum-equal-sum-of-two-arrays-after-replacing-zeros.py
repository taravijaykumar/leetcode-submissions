class Solution:
    def minSum(self, nums1: List[int], nums2: List[int]) -> int:
        '''

        { 0: 2, 1: 1, 2: 1, 3: 1 } sum1 = 6
        { 0: 1, 5: 1, 6: 1 } sum2 = 11



        { 0: 2, 2: 2 } sum1 = 4
        { 1: 0, 4: 1 } sum2 = 5
        '''

        sum1 = sum2 = 0
        zero1 = zero2 = 0

        for i1 in nums1:
            sum1 += i1
            if i1 == 0:
                sum1 += 1
                zero1 += 1

        for i2 in nums2:
            sum2 += i2
            if i2 ==0:
                sum2 += 1
                zero2 += 1
        
        if (zero1 == 0 and sum2 > sum1) or (zero2 == 0 and sum1 > sum2):
            return -1
        
        return max(sum1, sum2)

        
        