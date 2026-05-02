class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        '''
        [1,2,3,1,2,3,1,2,1,1,3] 3
        '''
        sums = {0: 1}
        count = 0
        subsum = 0

        for num in nums:
            subsum += num
            if subsum - k in sums:
                count += sums.get(subsum-k)
            sums[subsum] = sums.get(subsum, 0) + 1
            # print(subsum, sums)
        return count
