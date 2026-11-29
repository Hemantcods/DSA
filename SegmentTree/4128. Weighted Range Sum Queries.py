class Solution:
    def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        n=len(nums)
        # i*nums[i],nums[i] summation
        tree = [[0, 0] for _ in range(4 * n)]
        def build_Tree(idx,l,r):
            if l==r:
                tree[idx][0]=l*nums[l]
                tree[idx][1]=nums[l]
                return 
            mid=l+(r-l)//2
            build_Tree(2*idx +1,l,mid)
            build_Tree(2*idx +2,mid+1,r)
            tree[idx][0]=tree[2*idx+1][0]+tree[2*idx+2][0]
            tree[idx][1]=tree[2*idx+1][1]+tree[2*idx+2][1]
        def querry(i,l,r,ql,qr):
            # Case 1: No overlap
            if r < ql or l > qr:
                return [0, 0]
            # Case 2: Complete overlap
            if ql <= l and r <= qr:
                return tree[i]
            # partial
            mid=l+(r-l)//2
            left=querry(2*i +1,l,mid,ql,qr)
            right=querry(2*i +2 ,mid+1,r,ql,qr)
            return [left[0]+right[0],left[1]+right[1]]
        def update(i,idx,val,l,r):
            if l==r:
                tree[i][0]=l*val 
                tree[i][1]=val 
                return
            mid=l+(r-l)//2
            if idx<=mid:
                update(2*i +1,idx,val,l,mid)
            else:
                update(2*i +2,idx,val,mid+1,r)
            tree[i][0]=tree[2*i +1][0]+tree[2*i +2][0]
            tree[i][1]=tree[2*i +1][1]+tree[2*i +2][1]
            
        build_Tree(0,0,n-1)
        ans=[]
        for op,a,b in queries:
            if op==1:
                update(0,a,b,0,n-1)
            else:
                s1,s2=querry(0,0,n-1,a,b)
                wSum=s1-(a-1)*s2
                ans.append(wSum)
        return ans