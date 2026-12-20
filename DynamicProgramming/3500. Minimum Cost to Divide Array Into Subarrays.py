#  Brute Force

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pcost = [0] * (n + 1)
        pnums = [0] * (n + 1)
        for i in range(n):
            pnums[i + 1] = pnums[i] + nums[i]
            pcost[i + 1] = pcost[i] + cost[i]
        @lru_cache(None)
        def solve(l, i):
            if l == n:
                return 0
            best = float('inf')

            for r in range(l, n):
                costSum = pcost[r + 1] - pcost[l]
                numsSum = pnums[r + 1]
                total = (numsSum + k * i) * costSum
                best = min(best, total + solve(r + 1, i + 1))
            return best
        return solve(0, 1)


# Optimised Dp aproach eliminating i 
# 
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        pcost = [0] * (n + 1)
        pnums = [0] * (n + 1)
        dp=[-1]*(n)
        for i in range(n):
            pnums[i + 1] = pnums[i] + nums[i]
            pcost[i + 1] = pcost[i] + cost[i]
        def solve(l):
            if l==n:
                return 0
            if dp[l]!=-1:
                return dp[l]
            best=float('inf')
            for r in range(l,n):
                costSum=pcost[r+1]-pcost[l]
                costSuml=pcost[n]-pcost[l]
                X=pnums[r+1]*costSum
                Y=k*costSuml
                best= min(best,X+Y+solve(r+1))
            dp[l]=best
            return best
        return solve(0)