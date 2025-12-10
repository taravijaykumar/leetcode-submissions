class Solution:
    def heightChecker(self, heights: List[int]) -> int:
        # [1,1,4,2,1,3] => 3
        
        expected = sorted(heights)
        count = 0
        
        for i in range(len(heights)):
            if expected[i] != heights[i]:
                count += 1
                
        return count