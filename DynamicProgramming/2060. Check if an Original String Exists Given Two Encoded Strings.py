class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        dp = [[bytearray(1999) for _ in range(len(s2)+1)]for _ in range(len(s1)+1)]
        def solve(i,j,diff):
            if i==len(s1) and j==len(s2):
                dp[i][j][diff+999]=2 if diff==0 else 1
                return diff==0
            # memonisation
            if dp[i][j][diff+999]!=0:
                return dp[i][j][diff+999]==2
            # For digits
            if i<len(s1) and s1[i].isdigit():
                num=0
                for k in range(i,min(i+3,len(s1))):
                    if s1[k].isalpha():
                        break
                    num=num*10 + int(s1[k])
                    if solve(k+1,j,diff+num):
                        dp[i][j][diff+999]=2
                        return True        
            if j<len(s2) and s2[j].isdigit():
                num=0
                for k in range(j,min(j+3,len(s2))):
                    if s2[k].isalpha():
                        break
                    num=num*10 + int(s2[k])
                    if solve(i,k+1,diff-num):
                        dp[i][j][diff+999]=2
                        return True
            # s1 has extra unmatched character
            if diff>0 and j<len(s2) and s2[j].isalpha():
                if solve(i,j+1,diff-1):
                    dp[i][j][diff+999]=2
                    return True
            # s2 has extra unmatched character
            if diff<0 and i<len(s1) and s1[i].isalpha():
                if solve(i+1,j,diff+1):
                    dp[i][j][diff+999]=2
                    return True
            if diff==0 and i<len(s1) and j<len(s2) and s1[i].isalpha() and s1[i]==s2[j]:
                if solve(i+1,j+1,diff):
                    dp[i][j][diff+999]=2
                    return True
            dp[i][j][diff+999]=1
            return False
        return solve(0,0,0)