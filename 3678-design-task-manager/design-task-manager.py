from collections import defaultdict
from heapq import heappush, heappop

class TaskManager:

    def __init__(self, tasks):
        self.tasks = {}
        self.taskHeap = []
        self.userHeaps = defaultdict(list)

        for userId, taskId, priority in tasks:
            self.add(userId, taskId, priority)

    def add(self, userId, taskId, priority):
        self.tasks[taskId] = [priority, userId]

        heappush(self.taskHeap, (-priority, -taskId))
        heappush(self.userHeaps[userId], (-priority, -taskId))

    def edit(self, taskId, newPriority):
        self.tasks[taskId][0] = newPriority
        userId = self.tasks[taskId][1]

        heappush(self.taskHeap, (-newPriority, -taskId))
        heappush(self.userHeaps[userId], (-newPriority, -taskId))

    def rmv(self, taskId):
        del self.tasks[taskId]

    def execTop(self):
        while self.taskHeap:
            p, t = heappop(self.taskHeap)
            p, t = -p, -t

            if t in self.tasks and self.tasks[t][0] == p:
                return self.tasks.pop(t)[1]

        return -1

    def execUser(self, userId):
        executed = []
        heap = self.userHeaps.get(userId, [])

        while heap:
            p, t = heappop(heap)
            p, t = -p, -t

            if self.tasks.get(t) == [p, userId]:
                del self.tasks[t]
                executed.append(t)

        return executed