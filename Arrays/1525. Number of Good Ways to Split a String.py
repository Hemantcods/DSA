class Solution:
    def numSplits(self, s: str) -> int:
        n=len(s)
        prefix=[0]*n
        suffix=[0]*n
        s1=set()
        s2=set()
        for i in range(n):
            s1.add(s[i])
            s2.add(s[n-i-1])
            prefix[i]=len(s1)
            suffix[n-i-1]=len(s2)
        ans=0
        for i in range(n-1):
            if prefix[i]==suffix[i+1]:
                ans+=1
        return ans