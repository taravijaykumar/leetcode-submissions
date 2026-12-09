from random import choice

class RandomizedSet:
    def __init__(self):
        self.nums = []
        self.idxs = {}
        

    def insert(self, val: int) -> bool:
        if val in self.idxs:
            return False
    
        self.idxs[val] = len(self.nums)
        self.nums.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.idxs:
            return False
        
        # 1 2 3 4 5
          #1:0, 2:1, 4:3, 5:2
        
        del_idx = self.idxs[val] #2
        swap_num, swap_idx = self.nums[-1], self.idxs[self.nums[-1]] #5, 4

        self.nums[del_idx], self.nums[-1] = self.nums[-1], self.nums[del_idx] # 1 2 5 4 3

        self.idxs[swap_num] = del_idx
        del self.idxs[val]
        self.nums.pop()

        
        return True
        

    def getRandom(self) -> int:
        return choice(self.nums)
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()