class Solution:
    def resultingString(self, s: str) -> str:
        def isConsecutive(a,b):
            idx_a=ord(a)-ord('a')
            idx_b=ord(b)-ord('a')
            if abs(idx_a-idx_b)%24==1:
                return True
            return False
        ans=[]
        for i in range(len(s)):
            if ans and isConsecutive(s[i],ans[-1]):
                ans.pop()
            else:
                ans.append(s[i])
        return ''.join(ans)