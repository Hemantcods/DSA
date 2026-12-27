class Solution:
    def minimumEffortPath(self, height: list[list[int]]) -> int:
        def isSafe(x,y):
            if x>=0 and x<m and y>=0 and y<n:
                return True
            return False
        dirs=[[0,1],[1,0],[-1,0],[0,-1]]
        m,n=len(height),len(height[0])
        res=[[float('inf')]*n for _ in range(m)]
        que=[]
        heapq.heappush(que,[0,(0,0)])
        res[0][0]=0
        while que:
            d,node=heapq.heappop(que)
            x,y=node
            for a,b in dirs:
                X=a+x
                Y=b+y
                if isSafe(X,Y) and max(d,abs(height[x][y]-height[X][Y]))<res[X][Y]:
                    heapq.heappush(que,[max(d,abs(height[x][y]-height[X][Y])),(X,Y)])
                    res[X][Y]=max(d,abs(height[x][y]-height[X][Y]))
        return res[m-1][n-1]