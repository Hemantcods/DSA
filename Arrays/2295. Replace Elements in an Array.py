class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        mp={}
        n=len(nums)
        for i in range(n):
            mp[nums[i]]=i
        for old,new in operations:
            idx=mp[old]
            nums[idx]=new
            mp[new]=idx
        return nums