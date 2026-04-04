class Solution:
    def findMissingRanges(self, nums: List[int], lower: int, upper: int) -> List[List[int]]:
        ranges = []
        prev = lower - 1
        for num in nums + [upper + 1]:
            if num - prev > 1:
                ranges.append([prev + 1, num - 1])
            prev = num
        # print(ranges)
        return ranges
            
        