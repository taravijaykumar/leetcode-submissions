# class Solution:
#     def longestBalanced(self, s: str) -> int:
        # n = len(s)
        # res = 0
        
        # for i in range(n):
        #     cnt = defaultdict(int)
        #     for j in range(i, n):
        #         cnt[s[j]] += 1
        #         if len(set(cnt.values())) == 1:
        #             res = max(res, j - i + 1)
        # return res


from collections import defaultdict

class Solution:
    def duo(self, s, c1, c2):
        pos = {0: -1}
        delta = 0
        ans = 0

        for i, ch in enumerate(s):
            if ch not in (c1, c2):
                pos = {0: i}
                delta = 0
                continue

            delta += 1 if ch == c1 else -1

            if delta in pos:
                ans = max(ans, i - pos[delta])
            else:
                pos[delta] = i

        return ans

    def trio(self, s):
        pos = {(0, 0): -1}
        cnt = [0, 0, 0]  # a, b, c
        ans = 0

        for i, ch in enumerate(s):
            if ch == 'a':
                cnt[0] += 1
            elif ch == 'b':
                cnt[1] += 1
            elif ch == 'c':
                cnt[2] += 1
            else:
                continue  # skip if unexpected char

            key = (cnt[1] - cnt[0], cnt[2] - cnt[0])

            if key in pos:
                ans = max(ans, i - pos[key])
            else:
                pos[key] = i

        return ans

    def mono(self, s):
        ans = cnt = 0
        prev = None
        for ch in s:
            cnt = cnt + 1 if ch == prev else 1
            ans = max(ans, cnt)
            prev = ch
        return ans

    def longestBalanced(self, s):
        return max(
            self.mono(s),
            self.duo(s, 'a', 'b'),
            self.duo(s, 'a', 'c'),
            self.duo(s, 'b', 'c'),
            self.trio(s),
        )



            

        


