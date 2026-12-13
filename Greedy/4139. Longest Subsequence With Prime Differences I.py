class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        ans=1
        n=len(nums)
        def isPrime(n):
            if n<2:
                return False
            if n==2:
                return True
            if n%2==0:
                return False
            for d in range(3,isqrt(n)+1,2):
                if n%d==0:
                    return False
            return True
        last=0
        for j in range(n):
            if isPrime(j-last):
                ans+=1
                last=j
        return ans