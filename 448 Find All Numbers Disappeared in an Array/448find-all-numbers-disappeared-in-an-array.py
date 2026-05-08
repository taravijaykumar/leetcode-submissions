class Solution:
    def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
        nums_set = set(nums)
        res = []
        n = len(nums)

        for num in range(1, n + 1):
            if num not in nums_set:
                res.append(num)
        

        return res