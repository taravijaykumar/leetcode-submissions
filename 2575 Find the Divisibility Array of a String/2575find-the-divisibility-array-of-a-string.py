class Solution:
    def divisibilityArray(self, word: str, m: int) -> List[int]:
        ans = []
        num = 0

        if m == 1:
            return [1] * len(word)

        for i in range(len(word)):
            num = num * 10 + int(word[i])
            if num % m == 0:
                ans.append(1)
            else:
                ans.append(0)
            num = num % m
        return ans