class Solution:
    def buildArray(self, nums: List[int]) -> List[int]:
        ans = []
        for i, num in enumerate(nums):
            if i < len(nums) and nums[i] < len(nums):
                ans.append(nums[nums[i]])
        return ans