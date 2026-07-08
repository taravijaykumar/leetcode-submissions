class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        c = Counter(words[0])

        for word in words[1:]:
            cw = Counter(word)

            for key in c.keys():
                c[key] = min(c[key], cw[key])
        
        res = []
        for k, v in c.items():
            for _ in range(v):
                res.append(k)
        
        return res