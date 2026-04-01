class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        '''
Input: nums = [1,2,3,4,5,6,7], k = 3
Output: [5,6,7,1,2,3,4]
Explanation:
rotate 1 steps to the right: [7,1,2,3,4,5,6]
rotate 2 steps to the right: [6,7,1,2,3,4,5]
rotate 3 steps to the right: [5,6,7,1,2,3,4]
        
        '''
        
        # rotated = [0] * len(nums)
        # for i in range(len(nums)):
        #     rotated[(i+k) % len(nums)] = nums[i]
        # print(rotated)
        # nums[:] = rotated
        

        # nums[:] = nums[-k:] + nums[:-k]
        
        # k %= len(nums)
        # nums.reverse()
        # nums[:k] = reversed(nums[:k])
        # nums[k:] = reversed(nums[k:])
        
        '''
        nums = [1,2,3,4,5,6,7]
        k = 3
        
        1 → index 3
        4 → index 6
        7 → index 2
        3 → index 5
        6 → index 1
        2 → index 4
        5 → index 0
        '''
        n = len(nums)
        k %= n
        count = 0
        start = 0

        while count < n:
            current = start
            prev = nums[start]

            while True:
                next_idx = (current + k) % n
                nums[next_idx], prev = prev, nums[next_idx]
                current = next_idx
                count += 1

                if start == current:
                    break

            start += 1
        
        