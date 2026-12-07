class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        cur_max = max(candies)
        result = []

        for i, candy in enumerate(candies):
            result.append(candy + extraCandies >= cur_max)
        
        return result