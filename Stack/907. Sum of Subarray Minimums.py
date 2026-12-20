class Solution:
    def sumSubarrayMins(self, nums: list[int]) -> int:
        n = len(nums)
        st1 = []
        st2 = []
        NSL = [-1] * n
        NSR = [n] * n
        for i in range(n):
            while st1 and nums[st1[-1]] > nums[i]:
                st1.pop()
            if st1:
                NSL[i] = st1[-1]
            st1.append(i)
            idx = n-i-1
            while st2 and nums[st2[-1]] >= nums[idx]:
                st2.pop()
            if st2:
                NSR[idx] = st2[-1]
            st2.append(idx)
        ans = 0
        MOD = 10**9 + 7
        for i in range(n):
            ls = i - NSL[i]
            rs = NSR[i] - i
            ways = ls * rs
            totalSum = nums[i] * ways
            ans = (ans + totalSum) % MOD
        return ans