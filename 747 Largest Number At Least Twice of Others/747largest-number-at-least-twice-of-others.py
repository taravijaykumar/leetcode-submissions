class Solution:
    def dominantIndex(self, nums: List[int]) -> int:
        
        first_max = -inf
        second_max = -inf
        first_max_index = -1
        
        for i in range(len(nums)):
            
            if nums[i] >= first_max:
                second_max = first_max
                first_max = nums[i]
                first_max_index = i
                
            elif nums[i] >= second_max:
                second_max = nums[i]
            
        if first_max >= 2 * second_max:
            return first_max_index
        
        return -1
                
        
        