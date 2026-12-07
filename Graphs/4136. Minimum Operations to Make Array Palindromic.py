# DSU
class Solution:
    def minOperations(self, nums: list[int]) -> int:
        n=len(nums)
        parent=defaultdict(int)
        def find(x):
            if parent[x]==x:
                return parent[x]
            if parent[x]==0:
                parent[x]=x
                return x
            parent[x]=find(parent[x])
            return parent[x]
        ans=0
        n=len(nums)
        for i in range(n//2):
            a=find(nums[i])
            b=find(nums[n-i-1])
            if a!=b:
                parent[a]=b
                ans+=1
        return ans