class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        
        x = 0
        y = n
        res = []

        while y < 2*n:
            res.append(nums[x])
            res.append(nums[y])
            x += 1
            y += 1
        
        return res