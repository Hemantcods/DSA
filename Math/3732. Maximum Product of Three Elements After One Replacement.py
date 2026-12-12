class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n=len(nums)
        for i in range(n):
            nums[i]=abs(nums[i])
        nums.sort()
        return nums[-1]*nums[-2]*10**5