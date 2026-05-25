class Solution:
    def findBestValue(self, arr: List[int], target: int) -> int:

        def array_sum(candidate):
            total = 0
            for num in arr:
                total += min(num, candidate)
            return total

        min_diff = float('inf')
        arr.sort()
        ans = 0
        left, right = 0, max(arr)

        while left <= right:
            mid = (left+right) // 2
            sum = array_sum(mid)
            diff = abs(sum - target)
            
            if diff < min_diff:
                min_diff = diff
                ans = mid
            elif diff == min_diff:
                ans = min(mid, ans)

            if sum > target:
                right = mid - 1
            elif sum < target:
                left = mid + 1
            else:
                return mid
        return ans
