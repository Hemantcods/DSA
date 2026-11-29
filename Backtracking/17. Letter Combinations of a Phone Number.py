
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        if not digits:
            return []
        letters = [
            'abc', 'def', 'ghi', 'jkl',
            'mno', 'pqrs', 'tuv', 'wxyz'
        ]
        ans = []
        n = len(digits)
        def solve(idx, path):
            if idx==n:
                ans.append(path)
                return
            digit=int(digits[idx])
            for ch in letters[digit-2]:
                solve(idx+1,path+ch)
        solve(0, '')
        return ans
