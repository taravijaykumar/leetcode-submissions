class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        res = [0] * len(temperatures)
        stack = []

        for i, temp in enumerate(temperatures):
            while stack and stack[-1][1] < temp:
                j, ptemp = stack.pop()
                res[j] = i - j
            stack.append((i, temp))
        
        return res

            