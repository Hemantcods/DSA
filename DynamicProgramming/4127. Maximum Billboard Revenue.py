class Solution:
    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
        n=len(positions)
        left=[0]*(n+1)
        right=[0]*(n+1)
        for i in range(n):
            j=bisect_right(positions,positions[i]-gap,0,i)
            left[i+1]=max(left[i],revenue[i]+left[j])
        for j in range(n-1,-1,-1):
            nxt=bisect_left(positions,positions[j]+gap,j+1)
            right[j]=max(right[j+1],revenue[j]+right[nxt])
        ans=left[n]
        for i in range(n):
            l=bisect_right(positions,positions[i]-2*gap,0,i)
            r=bisect_left(positions,positions[i]+2*gap,i+1)
            total=(boost*revenue[i]+left[l]+right[r])
            ans=max(ans,total)
        return ans