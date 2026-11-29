class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        ans=1
        MOD=10**9 +7
        for i in range(n):
            if i>=k:
                ans=(ans*25)%MOD
            else:
                ans=(ans*26)%MOD
        return ans