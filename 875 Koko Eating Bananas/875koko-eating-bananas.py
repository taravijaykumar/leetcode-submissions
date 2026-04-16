class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:

        left, right = 1, max(piles)

        while left < right:
            hour = 0
            mid = (left + right) // 2

            for pile in piles:
                hour += math.ceil(pile/mid)

            if hour <= h:
                right = mid
            else:
                left = mid + 1
        
        return right
        