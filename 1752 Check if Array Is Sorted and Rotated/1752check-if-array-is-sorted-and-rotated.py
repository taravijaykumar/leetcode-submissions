class Solution:
    def check(self, nums: List[int]) -> bool:
        broken = False
        for i, num in enumerate(nums):
            prev = nums[i-1]
            if (prev > num):
                if broken:
                    return False
                broken = True
        return True