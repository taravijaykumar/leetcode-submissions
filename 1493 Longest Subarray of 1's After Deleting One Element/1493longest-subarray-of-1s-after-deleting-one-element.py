class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        zeros = 0
        max_len = 0
        start = 0

        for end, num in enumerate(nums):
            if num == 0:
                zeros += 1
            
            while zeros > 1:
                if nums[start] == 0:
                    zeros -= 1
                start += 1

            max_len = max(max_len, end - start)
        
        return max_len