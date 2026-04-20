class Solution:
    def triangleNumber(self, nums: List[int]) -> int:

        from typing import List

class Solution:
    def triangleNumber(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        count = 0

        for i in range(n - 1, 1, -1):
            left, right = 0, i - 1

            while left < right:
                if nums[left] + nums[right] > nums[i]:
                    count += right - left
                    right -= 1
                else:
                    left += 1

        return count
        
        # total = 0

        # def backtrack(start, path):
        #     nonlocal total
        #     # print(path)
        #     if len(path) == 3:
        #         a, b, c = path
        #         if a + b > c and b + c > a and c + a > b:
        #             total += 1
        #             return
        #     if len(path) > 3:
        #         return

        #     for i in range(start, len(nums)):
        #         path.append(nums[i])
        #         backtrack(i + 1, path)
        #         path.pop()
        
        # backtrack(0, [])
        # return total