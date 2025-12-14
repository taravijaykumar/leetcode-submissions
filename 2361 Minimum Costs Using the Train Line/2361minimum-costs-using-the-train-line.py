class Solution:
    def minimumCosts(self, regular: List[int], express: List[int], expressCost: int) -> List[int]:
        n = len(regular)

        dpR = [0] * (n + 1)
        dpE = [0] * (n + 1)

        dpR[0] = 0
        dpE[0] = expressCost

        res = [0]

        for i in range(n):
            dpR[i + 1] = min(
                dpR[i] + regular[i],
                dpE[i] + regular[i]
            )

            dpE[i + 1] = min(
                dpE[i] + express[i],
                dpR[i] + expressCost + express[i]
            )

            res.append(min(dpR[i + 1], dpE[i + 1]))

        return res[1:]


