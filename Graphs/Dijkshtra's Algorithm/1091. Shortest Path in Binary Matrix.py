class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        def isSafe(x,y):
            if x>=0 and x<m and y>=0 and y<n:
                return True
            return False
        # BFS
        dirs=[[1,1],[0,1],[1,0],[-1,-1],[0,-1],[-1,0],[1,-1],[-1,1]]
        m,n=len(grid),len(grid[0])
        if m==0 or n==0 or grid[0][0]!=0:
            return -1
        q=[]
        q.append([0,0])
        grid[0][0]=1
        level=0
        while q:
            N=len(q)
            while N>0:
                x,y=q.pop(0)
                if x==m-1 and y==n-1:
                    return level+1
                for a,b in dirs:
                    X=x+a
                    Y=y+b
                    if isSafe(X,Y) and grid[X][Y]==0:
                        q.append([X,Y])
                        grid[X][Y]=1
                N-=1
            level+=1
        return -1

# Dijkshtra
class Solution:
    def shortestPathBinaryMatrix(self, grid: list[list[int]]) -> int:
        def isSafe(x,y):
            if x>=0 and x<n and y>=0 and y<n:
                return True
            return False
        # Dijkshtra
        dirs=[[1,1],[0,1],[1,0],[-1,-1],[0,-1],[-1,0],[1,-1],[-1,1]]
        n=len(grid)
        if n==0 or grid[0][0]!=0:
            return -1
        res=[[float('inf')]*n for _ in range(n)]
        q=[]
        heapq.heappush(q,[0,(0,0)])
        grid[0][0]=1
        res[0][0]=0
        while q:
            d,node=heapq.heappop(q)
            for a,b in dirs:
                X=node[0]+a
                Y=node[1]+b
                if isSafe(X,Y) and grid[X][Y]==0 and  d+1<res[X][Y]:
                    heapq.heappush(q,[d+1,(X,Y)])
                    res[X][Y]=d+1
                    grid[X][Y]=1
        return -1 if res[n-1][n-1]==float('inf') else res[n-1][n-1]+1