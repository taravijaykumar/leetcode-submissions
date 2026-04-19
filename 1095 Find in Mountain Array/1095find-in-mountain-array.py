# """
# This is MountainArray's API interface.
# You should not implement it, or speculate about its implementation
# """
#class MountainArray:
#    def get(self, index: int) -> int:
#    def length(self) -> int:

class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        min_index = float('inf')

        n = mountainArr.length()

        # peak
        left, right = 1, n - 2
        while left < right:
            mid = (left + right) // 2
            if mountainArr.get(mid) < mountainArr.get(mid+1):
                left = mid + 1
            else:
                right = mid - 1
        peak = left

        # left 
        left, right = 0, peak
        while left <= right:
            mid = (left + right) // 2
            if mountainArr.get(mid) == target:
                min_index = min(min_index, mid)
                right = mid - 1
            elif mountainArr.get(mid) > target:
                right = mid - 1
            else:
                left = mid + 1

        # right 
        left, right = peak, n - 1
        while left <= right:
            mid = (left + right) // 2
            if mountainArr.get(mid) == target:
                min_index = min(min_index, mid)
                left = mid + 1
            elif mountainArr.get(mid) > target:
                left = mid + 1
            else:
                right = mid - 1
        
        return min_index if min_index != float('inf') else -1

