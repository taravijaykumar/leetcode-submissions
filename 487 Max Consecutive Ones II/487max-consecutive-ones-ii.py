class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # [1,0,1,1,0] = 4 [2,5]
        # [1,0,1,1,0,1] = 4
        
        with_flip = 0
        without_flip = 0
        
        max_with_flip = 0
        
        for i in range(len(nums)):
            if nums[i] == 1:
                without_flip += 1
                with_flip += 1
            else:
                with_flip = without_flip + 1
                without_flip = 0
            
            max_with_flip = max(max_with_flip, with_flip)
        
        return max_with_flip
    
    
                
        
        