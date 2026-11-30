class Solution:
    def minFlips(self, a: int, b: int, c: int) -> int:
        flip=0
        while (a!=0 or b!=0 or c!=0):
            if c&1==0:
                if a&1==1 and b&1==1:
                    flip+=2
                elif a&1==1 or b&1==1:
                    flip+=1
            if c&1==1:
                if a&1==0 and b&1==0:
                    flip+=1
            a>>=1
            b>>=1
            c>>=1
        return flip

# appraoach 2
class Solution:
    def minFlips(self, a: int, b: int, c: int) -> int:
        # by bit manipulation 
        # XOR of a|b with c gives bit count of unmatched
        # a&b gives count of missed 2 flip case counted as 1
        t=(a|b)^c
        return  t.bit_count()+(t&(a&b)).bit_count()