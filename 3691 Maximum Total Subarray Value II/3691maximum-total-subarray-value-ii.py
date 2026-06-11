import heapq
from typing import List

class Solution:
    def maxTotalValue(self, nums: List[int], k: int) -> int:
        n = len(nums)

        # Number of levels needed in sparse tables
        levels = n.bit_length()

        # Sparse tables for range maximum and minimum queries
        max_table = [[0] * levels for _ in range(n)]
        min_table = [[0] * levels for _ in range(n)]

        # Base case: intervals of length 1
        for i in range(n):
            max_table[i][0] = nums[i]
            min_table[i][0] = nums[i]

        # Build sparse tables
        for level in range(1, levels):
            length = 1 << (level - 1)

            for start in range(n - (1 << level) + 1):
                max_table[start][level] = max(
                    max_table[start][level - 1],
                    max_table[start + length][level - 1]
                )

                min_table[start][level] = min(
                    min_table[start][level - 1],
                    min_table[start + length][level - 1]
                )

        # Return maximum value in nums[left:right+1]
        def range_max(left: int, right: int) -> int:
            power = (right - left + 1).bit_length() - 1

            return max(
                max_table[left][power],
                max_table[right - (1 << power) + 1][power]
            )

        # Return minimum value in nums[left:right+1]
        def range_min(left: int, right: int) -> int:
            power = (right - left + 1).bit_length() - 1

            return min(
                min_table[left][power],
                min_table[right - (1 << power) + 1][power]
            )

        # Max-heap:
        # store (-value, left, right)
        # value = max(subarray) - min(subarray)
        heap = []

        for left in range(n):
            value = range_max(left, n - 1) - range_min(left, n - 1)
            heap.append((-value, left, n - 1))

        heapq.heapify(heap)

        answer = 0

        # Take the k largest subarray values
        while k:
            neg_value, left, right = heapq.heappop(heap)

            answer += -neg_value
            k -= 1

            # Generate next candidate:
            # same starting index, but shorten from the right
            if left < right:
                new_value = (
                    range_max(left, right - 1)
                    - range_min(left, right - 1)
                )

                heapq.heappush(
                    heap,
                    (-new_value, left, right - 1)
                )

        return answer