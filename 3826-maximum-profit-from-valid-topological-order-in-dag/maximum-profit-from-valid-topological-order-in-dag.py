class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # Fast path: if there are no dependencies, sort scores ascending
        if not edges:
            score.sort()
            return sum(s * (i + 1) for i, s in enumerate(score))

        # prereq[v] holds the bitmask of all nodes u with edge u -> v
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        full_mask = 1 << n
        dp = [-1] * full_mask
        dp[0] = 0

        for mask in range(full_mask):
            cur = dp[mask]
            if cur == -1:
                continue

            pos = mask.bit_count() + 1
            for u in range(n):
                bit = 1 << u
                # u is unvisited and all its prerequisites are already placed
                if not (mask & bit) and (mask & prereq[u]) == prereq[u]:
                    nxt = mask | bit
                    val = cur + score[u] * pos
                    if val > dp[nxt]:
                        dp[nxt] = val

        return dp[full_mask - 1]