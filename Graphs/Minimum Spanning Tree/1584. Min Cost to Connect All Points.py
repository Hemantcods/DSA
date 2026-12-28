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


# Kruskal'a Algo
# 
class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        adj=defaultdict(list)
        n=len(points)
        for i in range(n):
            x1,y1=points[i]
            for j in range(i+1,n):
                x2,y2=points[j]
                dis=abs(x1-x2)+abs(y1-y2)
                adj[i].append((j,dis))
                adj[j].append((i,dis))
        edges=[]
        parent=[i for i in range(n)]
        rank=[0]*n
        ans=0
        def find(x):
            if parent[x]==x:
                return x
            parent[x]=find(parent[x])
            return parent[x]
        def union(a,b):
            a_p=find(a)
            b_p=find(b)
            if a_p== b_p:
                return 
            if rank[a_p]>rank[b_p]:
                parent[b_p]=a_p
            elif(rank[a_p]<rank[b_p]):
                parent[a_p]=b_p
            else:
                parent[a_p]=b_p
                rank[b_p]+=1
        for u in range(n):
            for v,w in adj[u]:
                edges.append((w,u,v))
        edges.sort(key=lambda item:item[0])
        for wt,u,v in edges:
            u_p=find(u)
            v_p=find(v)
            if u_p==v_p:
                continue
            union(u,v)
            ans+=wt
        return ans