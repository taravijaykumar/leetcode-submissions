class WordDistance:

    def __init__(self, wordsDict: List[str]):
        self.data = defaultdict(list)

        for i, word in enumerate(wordsDict):
            self.data[word].append(i)

    def shortest(self, word1: str, word2: str) -> int:
        # w1 = self.data[word1]
        # w2 = self.data[word2]

        # res = float('inf')

        # for i in w1:
        #     for j in w2:
        #         res = min(res, abs(i - j))
        
        # return res
        
        w1 = self.data[word1]
        w2 = self.data[word2]

        l1 = l2 = 0
        res = float('inf')

        while l1 < len(w1) and l2 < len(w2):
            res = min(res, abs(w1[l1] - w2[l2]))
            if w1[l1] < w2[l2]:
                l1 += 1
            else:
                l2 += 1
        return res


# Your WordDistance object will be instantiated and called as such:
# obj = WordDistance(wordsDict)
# param_1 = obj.shortest(word1,word2)