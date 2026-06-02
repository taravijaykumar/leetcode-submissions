class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        self.merge_sort(nums)
        return nums
        
    def merge_sort(self, nums):
        temp = [0] * len(nums)

        def sort(l, r):
            if l >= r:
                return

            mid = (l + r) // 2

            sort(l, mid)
            sort(mid + 1, r)

            merge(l, mid, r)

        def merge(l, mid, r):
            i, j = l, mid + 1
            k = l

            while i <= mid and j <= r:
                if nums[i] <= nums[j]:
                    temp[k] = nums[i]
                    i += 1
                else:
                    temp[k] = nums[j]
                    j += 1
                k += 1

            while i <= mid:
                temp[k] = nums[i]
                i += 1
                k += 1

            while j <= r:
                temp[k] = nums[j]
                j += 1
                k += 1

            for x in range(l, r + 1):
                nums[x] = temp[x]

        sort(0, len(nums) - 1)