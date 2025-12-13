class Solution:
    def findSmallestInteger(self, nums: List[int], value: int) -> int:
        modded_nums = [num % value for num in nums]
        c = Counter(modded_nums)
        mex = 0

        '''
        c[5]
        '''
        print(c)
        while c[mex % value] > 0:    
            c[mex % value] -= 1
            mex += 1

        return mex