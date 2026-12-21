class Solution:
    def countPairs(self, n: int, edges: list[list[int]]) -> int:
        parent=[i for i in range(n)]
        rank=[0]*n
        def find(i):
            if parent[i]==i:
                return i
            parent[i]=find(parent[i])
            return parent[i]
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
        # Edges processing
        for u,v in edges:
            Union(u,v)
        # count componets
        comp=defaultdict(int)
        for i in range(n):
            i_p=find(i)
            comp[i_p]+=1
        ans=0
        print(parent)
        for componet in comp.keys():
            count=comp[componet]
            ans+=((count)*(n-count))
            n-=count
        return ans