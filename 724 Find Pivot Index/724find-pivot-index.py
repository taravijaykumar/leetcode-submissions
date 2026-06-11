class Solution(object):
    def pivotIndex(self, nums):
        S = sum(nums)
        leftsum = 0
        for i, x in enumerate(nums):
            if leftsum == (S - leftsum - x):
                return i
            leftsum += x
        return -1

# class Solution:
#     def pivotIndex(self, nums: List[int]) -> int:
#         prefix = [0] * (len(nums))
#         suffix = [0] * (len(nums))

#         for i, num in enumerate(nums):
#             if i == 0:
#                 prefix[i] = nums[i]
#             else:
#                 prefix[i] = prefix[i-1] + nums[i]
        
#         for i in range(len(nums)-1,-1,-1):
#             if i == len(nums)-1:
#                 suffix[i] = nums[i]
#             else:
#                 suffix[i] = suffix[i+1] + nums[i]

#         for i in range(len(prefix)):
#             if prefix[i] == suffix[i]:
#                 return i
#         return -1