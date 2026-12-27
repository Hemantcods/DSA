class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        adj=defaultdict(list)
        # adj list build 
        n=len(points)
        for i in range(n):
            x1,y1=points[i]
            for j in range(i+1,n):
                x2,y2=points[j]
                dis=abs(x1-x2)+abs(y1-y2)
                adj[i].append([j,dis])
                adj[j].append([i,dis])
        # Prims Algo
        que=[]
        inMST=[False]*n
        total=0
        heapq.heappush(que,(0,0))
        while que:
            wt,node=heapq.heappop(que)
            if inMST[node]:
                continue
            total+=wt
            inMST[node]=True
            for v,w in adj[node]:
                if not inMST[v]:
                    heapq.heappush(que,(w,v))
        return total
