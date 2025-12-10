class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        start = 0
        end = len(nums) - 1
        
        while start <= end:
            if nums[start] % 2 == 1: # odd
                if nums[end] % 2 == 0: #even
                    nums[start], nums[end] = nums[end], nums[start]
                    start += 1
                    end -= 1
                else:
                    end -= 1
            else:
                start += 1
        
        return nums
        