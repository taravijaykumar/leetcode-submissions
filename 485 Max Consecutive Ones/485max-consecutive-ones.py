class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_ones = temp_max = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                temp_max += 1
            else:
                max_ones = max(max_ones, temp_max)
                temp_max = 0
        return max(max_ones, temp_max)
            