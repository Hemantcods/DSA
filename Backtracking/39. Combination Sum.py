class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        n = len(candidates)
        ans = []

        def solve(i, rem, arr):
            if rem == 0:
                ans.append(arr.copy())
                return
            if i == n or rem < 0:
                return
            # Choose current element (can reuse it)
            arr.append(candidates[i])
            solve(i, rem - candidates[i], arr)
            arr.pop()
            # Skip current element
            solve(i + 1, rem, arr)
        solve(0, target, [])
        return ans