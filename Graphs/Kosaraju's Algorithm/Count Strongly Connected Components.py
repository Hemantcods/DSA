from collections import defaultdict
class Solution:
    def countSCC(self, adj):
        s=[]
        n=len(adj)
        visited=[False]*n
        def dfs(u):
            visited[u]=True
            for v in adj[u]:
                if not visited[v]:
                    dfs(v)
            s.append(u)
        def dfsTraversal(u):
            visited[u]=True
            for v in adjRev[u]:
                if not visited[v]:
                    dfsTraversal(v)
        for i in range(n):
            if not visited[i]:
                dfs(i)
        adjRev=defaultdict(list)
        for u in range(n):
            for v in adj[u]:
                adjRev[v].append(u)
        sccCount=0
        visited=[False]*n
        while s:
            node=s.pop()
            if not visited[node]:
                dfsTraversal(node)
                sccCount+=1
        return sccCount
        