class Solution:
    def findMinDifference(self, timePoints: List[str]) -> int:
        time_set = set(timePoints)
        
        minutes = [int(time[:2]) * 60 + int(time[3:]) for time in timePoints]
        minutes.sort()

        min_mins = float('inf')
        for i in range(len(minutes)-1):
            min_mins = min(min_mins, minutes[i+1] - minutes[i])
        
        min_mins = min(min_mins, 24*60 - (minutes[-1] - minutes[0]))

        return min_mins

