# Brute Force 
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        ans=0
        for i in range(n):
            mx=[]
            mn=[]
            for j in range(i,n):
                if mx and mx[-1]<nums[j]:
                    mx.append(nums[j])
                if mn and mn[-1]>nums[j]:
                    mn.append(nums[j])
                # Fill when they are empty
                if not mx:
                    mx.append(nums[j])
                if not mn:
                    mn.append(nums[j])
                if mx and mn:
                    ans+=(mx[-1]-mn[-1])
        return ans


# OPtimal using Stack
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        # sum of all subarray mins - sum of all subarray maxs
        # 1. Sum of all mins
        def SumofMins(nums):
            st=[]
            NSL=[-1]*n
            NSR=[n]*n
            for i in range(n):
                while st and nums[st[-1]]>nums[i]:
                    st.pop()
                if st:
                    NSL[i]=st[-1]
                st.append(i)
            st=[]
            for i in range(n-1,-1,-1):
                while st and nums[st[-1]]>=nums[i]:
                    st.pop()
                if st:
                    NSR[i]=st[-1]
                st.append(i)
            ans=0
            for i in range(n):
                ll=i-NSL[i]
                rl=NSR[i]-i
                ways=ll*rl
                ans+=(ways)*nums[i]
            return ans
        # 2. Sum of all maxs
        def SumofMaxs(nums):
            st=[]
            NBL=[-1]*n
            NBR=[n]*n
            for i in range(n):
                while st and nums[st[-1]]<nums[i]:
                    st.pop()
                if st:
                    NBL[i]=st[-1]
                st.append(i)
            st=[]
            for i in range(n-1,-1,-1):
                while st and nums[st[-1]]<=nums[i]:
                    st.pop()
                if st:
                    NBR[i]=st[-1]
                st.append(i)
            ans=0
            for i in range(n):
                ll=i-NBL[i]
                rl=NBR[i]-i
                ways=ll*rl
                ans+=(ways)*nums[i]
            return ans
        return SumofMaxs(nums)-SumofMins(nums)