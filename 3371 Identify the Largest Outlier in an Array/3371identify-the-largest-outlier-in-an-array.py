class Solution:
    def getLargestOutlier(self, nums: List[int]) -> int:
        sums = []
        outliers = []

        # [2,3,5,10]

        counts = defaultdict(int)
        for num in nums:
            counts[num] += 1
        
        total = sum(nums)
        max_outlier = float("-inf")
        for num in counts.keys():
            maybe_outlier = total - 2 * num

            if maybe_outlier in counts:
                if maybe_outlier != num or counts[num] >1:
                    max_outlier = max(max_outlier, maybe_outlier)
        
        return max_outlier





        