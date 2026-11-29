class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        n = len(candidates)
        candidates.sort()
        ans = []
        def solve(start, rem, arr):
            if rem == 0:
                ans.append(arr.copy())
                return
            for i in range(start, n):
                # Skip duplicates at the same level
                if i > start and candidates[i] == candidates[i-1]:
                    continue
                if candidates[i] > rem:
                    break
                arr.append(candidates[i])
                solve(i + 1, rem - candidates[i], arr)
                arr.pop()
        solve(0, target, [])
        return ans