class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n=len(nums)
        prefix=[1]*n  # ending at i
        suffix=[1]*n  #longest starting at i
        ans=1
        for i in range(1,n):
            if nums[i]>=nums[i-1]:
                prefix[i]=prefix[i-1]+1
                ans=max(ans,prefix[i])
            if nums[n-i]>=nums[n-i-1]:
                suffix[n-i-1]=suffix[n-i]+1
                ans=max(ans,suffix[n-i-1])

        for i in range(n):
            left = prefix[i - 1] if i > 0 else 0
            right = suffix[i + 1] if i < n - 1 else 0
            # Extend using only the left side
            ans = max(ans, left + 1)
            # Extend using only the right side
            ans = max(ans, right + 1)
            # Join both sides if a valid replacement exists
            if i > 0 and i < n - 1:
                if nums[i - 1] <= nums[i + 1]:
                    ans = max(ans, left + 1 + right)
        return ans