class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        
        left, right = 0, len(nums) - 1
        leftmost = -1

        while left <= right:
            mid = (left + right) // 2
            
            if nums[mid] > target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                leftmost = mid
                right = mid - 1
            
            
        
        left, right = 0, len(nums) - 1
        rightmost = -1

        while left <= right:
            mid = (left + right) // 2
            
            if nums[mid] > target:
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                rightmost = mid
                left = mid + 1
        
        if leftmost == -1 or rightmost == -1:
            return [-1, -1]

        return [leftmost, rightmost]