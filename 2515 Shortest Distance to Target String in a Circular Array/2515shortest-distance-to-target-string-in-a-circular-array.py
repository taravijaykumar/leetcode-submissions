class Solution:
    def closestTarget(self, words: List[str], target: str, startIndex: int) -> int:
        

        if words[startIndex] == target:
            return 0
        n = len(words)

        steps = 0

        while steps < n:
            steps += 1

            left = (startIndex - steps + n) % n
            right = (startIndex + steps + n) % n

            print(left, right)
            if words[left] == target or words[right] == target:
                return steps
            
        
        return -1