class Solution:
    def replaceDigits(self, s: str) -> str:
        ans=''
        n=len(s)
        for i in range(n):
            if s[i].isalpha():
                ans+=s[i]
                continue
            dig=int(s[i])
            ans+=chr(ord(s[i-1])+dig)
        return ans