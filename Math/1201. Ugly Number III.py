class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab=lcm(a,b)
        ac=lcm(a,c)
        bc=lcm(b,c)
        abc=lcm(ab,c)
        l,r=1,2*10**9
        while l<r:
            mid=l+(r-l)//2
            count=mid//a +mid//b + mid//c
            count+=mid//abc
            count-=mid//ab +mid//bc +mid//ac
            if count>=n:
                r=mid
            else:
                l=mid+1
        return l