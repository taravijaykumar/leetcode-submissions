class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        # res =[]
        # for i in range(len(nums)):
        #     total = 0
        #     for j in range(len(nums)):
        #         if i != j and nums[j] < nums[i]:
        #             total += 1
        #     res.append(total)
        # return res

        temp = sorted(nums)
        mapping = {}
        result = []
        for i in range(len(temp)):
            if temp[i] not in mapping:
                mapping[temp[i]] = i
        for i in range(len(nums)):
            result.append(mapping[nums[i]])
        return result