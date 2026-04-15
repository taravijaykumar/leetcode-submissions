class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Initialize our variables using the first element.
        current_subarray = max_subarray = nums[0]

        # Start with the 2nd element since we already used the first one.
        for i in range(1, len(nums)):
            # If current_subarray is negative, throw it away. Otherwise, keep adding to it.
            current_subarray = max(nums[i], current_subarray + nums[i])
            max_subarray = max(max_subarray, current_subarray)

        return max_subarray