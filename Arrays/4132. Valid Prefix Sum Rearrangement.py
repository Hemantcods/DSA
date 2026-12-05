class Solution:
    def rearrangeArray(self, nums: list[int], k: int) -> list[int]:
        s=sum(nums)
        n=len(nums)
        if s==k:
            return []
        if s<k:
            return nums
        nums.sort()
        prefix=0
        for i in range(n):
            prefix+=nums[i]
            if prefix==k:
                # swap with the 
                if nums[0]==nums[n-1]:
                    return []
                if nums[n-1]>nums[i]:
                    nums[i],nums[n-1]=nums[n-1],nums[i]
                else:
                    nums[0],nums[n-1]=nums[n-1],nums[0]
                break

        return nums
                    