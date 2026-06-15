class Solution:
    def mapWordWeights(self, words: List[str], weights: List[int]) -> str:
        res = ""

        for word in words:
            weight = 0
            for i, c in enumerate(word):
                weight += (weights[ord(c) - ord('a')])
            res += chr(ord('z') - (weight % 26))
        
        return res