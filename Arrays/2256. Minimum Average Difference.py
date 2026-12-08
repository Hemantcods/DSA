class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        s=sum(nums)
        n=len(nums)
        ans=float('inf')
        pref=0
        idx=0
        for i in range(n):
            pref+=nums[i]
            starting=(pref)//(i+1)
            last=0
            if i<n-1:
                last=(s-pref)//(n-i-1)
            newDiff=abs(starting-last)
            if newDiff<ans:
                idx=i
                ans=newDiff
            if ans==0:
                return idx
        return idx
