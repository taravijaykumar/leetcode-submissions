class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        '''
        [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k = 3
         0 1 2 3 4 5 6 7 8 9 
        '''
        left = 0
        zeros = 0
        longest = 0

        for right in range(0, len(nums)):
            if nums[right] == 0:
                zeros += 1
            
            while zeros > k:
                if nums[left] == 0:
                    zeros -= 1
                left += 1
            
            longest = max(longest, right - left + 1)
        return longest

        