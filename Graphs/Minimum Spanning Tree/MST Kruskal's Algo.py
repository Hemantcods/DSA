import heapq
class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        n=len(adj)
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