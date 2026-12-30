# Using Bit Mask(ai solution)
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= (1 << u)
        full = (1 << n) - 1
        @cache
        def dp(mask):
            if mask == full:
                return 0
            pos = mask.bit_count() + 1
            ans = 0
            for i in range(n):
                # Already processed
                if mask & (1 << i):
                    continue
                # Check prerequisites
                if (mask & pre[i]) != pre[i]:
                    continue
                profit = score[i] * pos
                ans = max(ans,profit + dp(mask | (1 << i)))
            return ans

        return dp(0)