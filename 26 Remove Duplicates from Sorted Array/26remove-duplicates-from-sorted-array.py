class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        '''
        Input: nums = [0,0,1,1,1,2,2,3,3,4] 10
    Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]
        
        '''
        size = len(nums)
        insertIndex = 1
        for i in range(1, size):
            # Found unique element
            if nums[i - 1] != nums[i]:
                # Updating insertIndex in our main array
                nums[insertIndex] = nums[i]
                # Incrementing insertIndex count by 1
                insertIndex = insertIndex + 1
        return insertIndex
    