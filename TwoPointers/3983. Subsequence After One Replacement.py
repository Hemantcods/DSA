class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m,n=len(t),len(s)
        leftFreeidx=[m+1]*n
        rightFreeidx=[-1]*n
        j=0
        for i in range(n):
            while j<m and s[i]!=t[j]:
                j+=1
                if j==m:
                    break
            leftFreeidx[i]=j+1
            j+=1
        j=m-1
        for i in range(n-1,-1,-1):
            while j>=0 and s[i]!=t[j]:
                j-=1
                if j<0:
                    break
            rightFreeidx[i]=j-1
            j-=1
        
        for i in range(n):
            leftFree=leftFreeidx[i-1] if i>0 else 0
            rightFree=rightFreeidx[i+1] if i+1<n else m-1
            if leftFree<=rightFree:
                return True
        return False