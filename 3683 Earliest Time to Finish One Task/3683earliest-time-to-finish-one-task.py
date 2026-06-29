class Solution:
    def earliestTime(self, tasks: List[List[int]]) -> int:
        mint = float('inf')
        for task in tasks:
            mint = min(mint, task[0] + task[1])
        return mint