class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        '''       
        1 0 1 1
        1: [0] 
        0: [1]
        
        1: [0,3]
        2: [1,4]
        3: [2,5]
        
        '''
        
        result = False
        
        index = {}
        
        for i in range(len(nums)):
            if nums[i] in index.keys():
                val = abs(index[nums[i]] - i)
                if val <= k:
                    return True
            index[nums[i]] = i
        
        return result
        