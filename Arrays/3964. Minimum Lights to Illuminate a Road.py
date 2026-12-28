class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        covered = [0] * (n + 1)
        for i, r in enumerate(lights):
            if r > 0:
                l = max(0, i - r)
                right = min(n - 1, i + r)
                covered[l] += 1
                covered[right + 1] -= 1
        ans = 0
        total = 0
        for i in range(n):
            total += covered[i]
            if total == 0:
                ans += 1
                right = min(n - 1, i + 2)
                covered[i] += 1
                covered[right + 1] -= 1
                total += 1
        return ans