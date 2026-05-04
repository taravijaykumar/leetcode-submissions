class Solution:
    def numSmallerByFrequency(self, queries: List[str], words: List[str]) -> List[int]:
        
        def f(s):
            counts = defaultdict(int)
            res = 1
            min_c = "z"
            for c in s:
                counts[c] += 1
                if ord(c) <= ord(min_c):
                    min_c = c
                    res = counts[c]
            return res

        fs = defaultdict(list)
        for word in words:
            fs[f(word)].append(word)

        res = []
        for query in queries:
            count = 0
            fq = f(query)
            for k, v in fs.items():
                if fq < k:
                    count += len(v)
            res.append(count)
        
        return res
                
