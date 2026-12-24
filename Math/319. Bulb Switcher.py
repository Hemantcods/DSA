# Only the square number remains turned on
class Solution:
    def bulbSwitch(self, n: int) -> int:
        ans=0
        # count all squares
        for i in range(1,n+1):
            if i*i <=n:
                ans+=1
            if i*i>n:
                break
        return ans


# Optimal Soulution - Just find square root of number and round it off
# 
class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(math.sqrt(n))