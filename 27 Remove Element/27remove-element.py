class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        '''
        [0,1,2,2,3,0,4,2]
        [0,1,2,2,3,0,4,2]
        [0,1,2,2,3,0,4,2]
        [0,1,4,2,3,0,4,2] swap nums[i] and last elem that is not val. inc i, reduce last pointer
        [0,1,4,0,3,0,4,2] swap nums[i] and last elem that is not val. inc i, reduce last pointer
        
        
        [3,2,2,3] 3
        p = 3, i = 0
        [2, 2, 3, 3]
        
        '''
        p = len(nums) - 1
        i = 0
        for num in nums:
            if num != val:
                nums[i] = num
                i += 1
        return i
            
            
        