class Solution:

    def __init__(self, nums: List[int]):
        self.arr = nums
        self.pos = list(nums)
        

    def reset(self) -> List[int]:
        self.arr = self.pos
        self.pos = list(self.pos)
        return self.arr
        

    def shuffle(self) -> List[int]:
        temp = list(self.arr)
        
        for i in range(len(self.arr)):
            idx = random.randrange(len(temp))
            pop = temp.pop(idx)
            self.arr[i] = pop
            
        return self.arr
            


# Your Solution object will be instantiated and called as such:
# obj = Solution(nums)
# param_1 = obj.reset()
# param_2 = obj.shuffle()