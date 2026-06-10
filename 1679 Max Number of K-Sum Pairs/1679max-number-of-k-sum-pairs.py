from collections import defaultdict

class Solution:
    def maxOperations(self, nums: List[int], k: int) -> int:
        seen = defaultdict(int)
        operations = 0

        for num in nums:
            comp = k - num

            if seen[comp] > 0:
                seen[comp] -= 1
                operations += 1
            else:
                seen[num] += 1

        return operations