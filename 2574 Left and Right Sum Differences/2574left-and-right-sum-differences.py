class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        leftSum = [0]
        rightSum = [0] * len(nums)
        ans = [0] * len(nums)

        for num in nums:
            leftSum.append(leftSum[-1] + num)
        
        for i in range(len(nums)-2,-1,-1):
            rightSum[i] = rightSum[i+1] + nums[i+1]
        
        for i in range(len(nums)):
            ans[i] = abs(leftSum[i] - rightSum[i])
        
        return ans