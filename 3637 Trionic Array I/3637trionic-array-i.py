class Solution:
    def isTrionic(self, nums: List[int]) -> bool:
        prev = nums[0]
        p = q = 0
        i = 1

        while i < len(nums) and nums[i] > nums[i-1]:
            i += 1
        p = i - 1
    
        while i < len(nums) and nums[i] < nums[i-1]:
            i += 1
        q = i - 1

        while i < len(nums) and nums[i] > nums[i-1]:
            i += 1
        n = i - 1

        return p != 0 and p != q and n == len(nums) - 1 and n != q

