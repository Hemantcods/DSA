class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = [-1] * 26
        ans = 0
        for i, ch in enumerate(s):
            idx = ord(ch) - ord('a')
            ans += (i - last[idx]) * (n - i)
            last[idx] = i
        return ans                    



class Solution:
    def appealSum(self, s: str) -> int:
        n=len(s)
        last=[-1]*26
        ans=0
        for ch in "abcdefghijklmnopqrstuvwxyz":
            idx=ord(ch)-ord('a')
            count=0
            for i in range(n):
               if s[i]==ch:
                count=i-last[idx]-1
                ans -= count * (count + 1) // 2
                last[idx] = i
            count = n - last[idx] - 1
            ans -= count * (count + 1) // 2
            ans += n * (n + 1) // 2
        return ans                    
                