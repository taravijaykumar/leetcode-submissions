from heapq import heappush, heappop

class Solution:
    def getOrder(self, tasks: list[list[int]]) -> list[int]:
        order = []
        taskHeap = []
        t = 0
        i = 0
        n = len(tasks)

        tasks = sorted(
            (et, pt, idx)
            for idx, (et, pt) in enumerate(tasks)
        )

        while i < n or taskHeap:
            # Jump forward if CPU is idle
            if not taskHeap:
                t = max(t, tasks[i][0])

            # Add all newly available tasks
            while i < n and tasks[i][0] <= t:
                et, pt, idx = tasks[i]
                heappush(taskHeap, (pt, idx))
                i += 1

            # Execute shortest available task
            pt, idx = heappop(taskHeap)
            t += pt
            order.append(idx)

        return order