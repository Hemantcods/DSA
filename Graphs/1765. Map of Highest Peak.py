class Solution:
    def highestPeak(self, isWater: list[list[int]]) -> list[list[int]]:
        # 0-> land
        # 1-> wanter
        # height water=0
        m,n=len(isWater),len(isWater[0])
        height=[[-1]*n for _ in range(m)]
        q=deque()
        for i in range(m):
            for j in range(n):
                if isWater[i][j]:
                    q.append((i,j))
                    height[i][j]=0
        h=1
        dirs=[(1,0),(0,1),(-1,0),(0,-1)]
        while q:
            count=len(q)
            for c in range(count):
                x,y=q.popleft()
                for a,b in dirs:
                    X=x+a
                    Y=y+b
                    if 0<=X<m and 0<=Y<n and height[X][Y]==-1:
                        height[X][Y]=h
                        q.append((X,Y))
            if q:
                h+=1
        return height