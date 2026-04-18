class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        longest = 0
        delta = 0
        seen = {0: -1}

        for i, num in enumerate(nums):
            if num == 0:
                delta += 1
            else:
                delta -= 1

            if delta in seen:
                longest = max(longest, i - seen[delta])
            else:
                seen[delta] = i
            # print(num, delta, seen, longest)
        
        return longest