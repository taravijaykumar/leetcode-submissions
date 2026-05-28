class Solution:
    def beautifulIndices(self, s: str, a: str, b: str, k: int) -> List[int]:
        res = []

        a_idx, b_idx = [], []

        for i in range(len(s) - len(a) + 1):
            if s[i:i+len(a)] == a:
                a_idx.append(i)
        for j in range(len(s) - len(b) + 1):
            if s[j:j+len(b)] == b:
                b_idx.append(j)

        for i in a_idx:
            for j in b_idx:
                if abs(i-j) <= k:
                    res.append(i)
                    break
        # print(a_idx, b_idx)
        return res

        