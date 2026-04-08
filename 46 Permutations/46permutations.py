class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        combos = []
        used = [False] * len(nums)
        
        def backtrack(path):
            if len(path) == len(nums):
                combos.append(path[:])  # copy!
                return
            
            for num in nums:
                if num not in path:
                    path.append(num)
                    backtrack(path)
                    path.pop()
        
        backtrack([])
        return combos