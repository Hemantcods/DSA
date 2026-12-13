class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        n=len(nums)
        def digSum(num):
            sm=0
            while num>0:
                dig=num%10
                sm+=dig
                num=num//10
            return sm
        ans=0
        freq=defaultdict(int)
        for j in range(n):
            if j-d>=0:
                freq[digSum(nums[j-d])]+=1
            sm=digSum(nums[j])
            ans+=freq[sm]
        return ans