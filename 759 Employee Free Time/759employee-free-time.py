class Solution:
    def employeeFreeTime(self, schedule):
        # Step 1: Flatten all intervals
        intervals = []
        for employee in schedule:
            for interval in employee:
                intervals.append(interval)

        # Step 2: Sort by start time
        intervals.sort(key=lambda x: x.start)

        result = []
        prev_end = intervals[0].end

        # Step 3: Find gaps
        for i in range(1, len(intervals)):
            curr = intervals[i]

            # gap found
            if curr.start > prev_end:
                result.append(Interval(prev_end, curr.start))

            # merge intervals
            prev_end = max(prev_end, curr.end)

        return result
