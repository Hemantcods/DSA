class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        parent=[i for i in range(n)]
        rank=[0]*n
        if len(connections)<n-1:
            return -1
        def find(x):
            if x==parent[x]:
                return x
            parent[x]=find(parent[x])
            return parent[x]
        def Union(x,y):
            x_p=find(x)
            y_p=find(y)
            if x_p==y_p:
                return
            if rank[x_p]>rank[y_p]:
                parent[y_p]=x_p
            elif rank[y_p]>rank[x_p]:
                parent[x_p]=y_p
            else:
                parent[x_p]=y_p
                rank[y_p]+=1
        
        comp=n
        for a,b in connections:
            if find(a)!=find(b):
                Union(a,b)
                comp-=1
        return comp-1