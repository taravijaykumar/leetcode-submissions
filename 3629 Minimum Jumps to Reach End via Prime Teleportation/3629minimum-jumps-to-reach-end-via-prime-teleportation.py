from collections import deque, defaultdict
import math

class Solution:
    def minJumps(self, nums):
        def get_factors(x):
            factors = set()
            for i in range(1, int(math.sqrt(x)) + 1):
                if x % i == 0:
                    factors.add(i)
                    factors.add(x // i)
            return factors

        n = len(nums)

        # factor -> indices
        factor_map = defaultdict(list)
        for i, num in enumerate(nums):
            for f in get_factors(num):
                factor_map[f].append(i)

        queue = deque([(0, 0)])
        seen = {0}
        used_factors = set()

        while queue:
            i, steps = queue.popleft()

            if i == n - 1:
                return steps

            # left/right
            for nei in (i - 1, i + 1):
                if 0 <= nei < n and nei not in seen:
                    seen.add(nei)
                    queue.append((nei, steps + 1))

            num = nums[i]

            # only if prime → use factor map
            if num > 1 and all(num % k for k in range(2, int(math.sqrt(num)) + 1)):
                if num not in used_factors:
                    for j in factor_map[num]:
                        if j not in seen:
                            seen.add(j)
                            queue.append((j, steps + 1))
                    used_factors.add(num)

        return -1