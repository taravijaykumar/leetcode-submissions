from collections import defaultdict
from bisect import bisect_left

class Solution:
    def solveQueries(self, nums, queries):
        hashmap = defaultdict(list)
        n = len(nums)
        
        # Build index map
        for i, num in enumerate(nums):
            hashmap[num].append(i)
        
        res = []

        for q in queries:
            num = nums[q]
            indices = hashmap[num]

            if len(indices) == 1:
                res.append(-1)
                continue

            pos = bisect_left(indices, q)

            # neighbors (circular)
            left = indices[pos - 1] if pos > 0 else indices[-1]
            right = indices[pos + 1] if pos < len(indices) - 1 else indices[0]

            # compute circular distances
            def dist(a, b):
                d = abs(a - b)
                return min(d, n - d)

            res.append(min(dist(q, left), dist(q, right)))

        return res