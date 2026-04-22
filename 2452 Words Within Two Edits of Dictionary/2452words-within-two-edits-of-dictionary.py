class Solution:
    def twoEditWords(self, queries: List[str], dictionary: List[str]) -> List[str]:
        res = []
        for word1 in queries:
            for word2 in dictionary:
                k = 0
                for i in range(len(word1)):
                    if word1[i] != word2[i]:
                        k += 1
                if k <= 2:
                    res.append(word1)
                    break
        
        return res


                
