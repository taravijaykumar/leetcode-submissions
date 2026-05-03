class Leaderboard:

    def __init__(self):
        self.leaderboard = defaultdict(int)

    def addScore(self, playerId: int, score: int) -> None:
        self.leaderboard[playerId] += score

    def top(self, K: int) -> int:
        scores = list(self.leaderboard.values())
        scores = [-s for s in scores]
        heapq.heapify(scores)
        i = 0
        total = 0
        while i < K:
            total += (-heapq.heappop(scores))
            i += 1
        return total
        

    def reset(self, playerId: int) -> None:
        if playerId in self.leaderboard:
            del self.leaderboard[playerId]
        


# Your Leaderboard object will be instantiated and called as such:
# obj = Leaderboard()
# obj.addScore(playerId,score)
# param_2 = obj.top(K)
# obj.reset(playerId)