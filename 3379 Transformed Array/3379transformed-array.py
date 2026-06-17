class Solution:
    def constructTransformedArray(self, nums: List[int]) -> List[int]:
        result = []
        n = len(nums)

        for i, num in enumerate(nums):
            if num == 0:
                result.append(num)
            elif num > 0:
                result.append(nums[(i + num) % n])
            else:
                result.append(nums[(i - abs(num)) % n])
        
        return result