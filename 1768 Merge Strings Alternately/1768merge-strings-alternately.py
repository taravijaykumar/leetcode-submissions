class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        w1 = w2 = 0

        w = ""

        while len(w) != len(word1) + len(word2):
            if w1 < len(word1):
                w += word1[w1]
                w1 += 1
            if w2 < len(word2):   
                w += word2[w2]
                w2 += 1
        return w
