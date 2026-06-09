class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        def quicksort(nums):
            if len(nums) <= 1:
                return nums

            left = [x for x in nums if x < pivot]
            mid = [x for x in nums if x == pivot]
            right = [x for x in nums if x > pivot]

            return left + mid + right
        
        return quicksort(nums)