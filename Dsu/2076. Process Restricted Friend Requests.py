class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent=[i for i in range(n)]
        blocked=[set() for _ in range(n)]
        size=[1]*n
        for u,v in restrictions:
            blocked[u].add(v)
            blocked[v].add(u)
        def find(i):
            if i!=parent[i]:
                parent[i]=find(parent[i])
            return parent[i]
        ans=[]
        for u,v in requests:
            a=find(u)
            b=find(v)
            if a==b:
                ans.append(True)
                continue
            if b in blocked[a]:
                ans.append(False)
                continue
            ans.append(True)
            if size[a]<size[b]:
                a,b=b,a
            for x in list(blocked[b]):
                blocked[x].discard(b)
                if x!=a:
                    blocked[x].add(a)
                    blocked[a].add(x)
            parent[b]=a
            size[a]+=size[b]
            blocked[b].clear()
        return ans