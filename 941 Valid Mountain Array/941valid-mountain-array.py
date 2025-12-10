class Solution:
    def validMountainArray(self, arr: List[int]) -> bool:
        pivot = 0
        if len(arr) < 3:
            return False
        for i in range(1, len(arr)):
            if arr[i-1] == arr[i] or (arr[i-1] > arr[i] and i == 1):
                return False
            if arr[i-1] > arr[i]:
                pivot = i
                break
        
        for i in range(pivot+1, len(arr)):
            if arr[i-1] <= arr[i]:
                return False
        
        return True
        