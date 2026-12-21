class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        # only ans add up when min==max
        n=len(nums)
        ans=n
        count=0
        for i in range(1,n):
            if nums[i]==nums[i-1]:
                count+=1
                ans+=count
                continue
            count=0
        return ans