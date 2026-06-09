class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        arr = sorted(nums)
        mid = (len(nums) + 1) // 2

        small = arr[:mid][::-1]
        large = arr[mid:][::-1]

        nums[::2] = small
        nums[1::2] = large