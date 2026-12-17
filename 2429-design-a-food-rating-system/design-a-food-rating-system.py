class FoodRatings:

    def __init__(self, foods: list[str], cuisines: list[str], ratings: list[int]):
        self.heap = defaultdict(list)
        self.cuisines = {}
        self.ratings = {}

        for i in range(len(foods)):
            heappush(self.heap[cuisines[i]], [-ratings[i], foods[i]])
            self.cuisines[foods[i]] = cuisines[i]
            self.ratings[foods[i]] = ratings[i]
        

    def changeRating(self, food: str, newRating: int) -> None:
        cuisine = self.cuisines[food]
        self.ratings[food] = newRating
        heappush(self.heap[cuisine], [-newRating, food])        

    def highestRated(self, cuisine: str) -> str:
        while self.heap[cuisine]:
            r, f = self.heap[cuisine][0]

            if r == -self.ratings[f]:
                return f

            heappop(self.heap[cuisine])

        return ""
        


# Your FoodRatings object will be instantiated and called as such:
# obj = FoodRatings(foods, cuisines, ratings)
# obj.changeRating(food,newRating)
# param_2 = obj.highestRated(cuisine)