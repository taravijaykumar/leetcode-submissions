from collections import defaultdict
from typing import List

class Solution:
    def maxAmount(
        self,
        initialCurrency: str,
        pairs1: List[List[str]],
        rates1: List[float],
        pairs2: List[List[str]],
        rates2: List[float],
    ) -> float:

        def relax(pairs, rates, best):
            # Bellman–Ford style relaxation (maximize)
            updated = True
            while updated:
                updated = False
                for (u, v), r in zip(pairs, rates):
                    if best[u] * r > best[v]:
                        best[v] = best[u] * r
                        updated = True
                    if best[v] / r > best[u]:
                        best[u] = best[v] / r
                        updated = True

        best = defaultdict(float)
        best[initialCurrency] = 1.0

        # Day 1
        relax(pairs1, rates1, best)

        # Day 2
        relax(pairs2, rates2, best)

        return best[initialCurrency]
