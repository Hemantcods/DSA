# DFS
# 
class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        # code here
        n=len(adj)
        col=[-1]*n
        def CheckDFS(u,colour):
            col[u]=colour
            for v in adj[u]:
                if col[v]==col[u]:
                    return False
                if col[v]==-1:
                    ncolour=1-colour
                    if not CheckDFS(v,ncolour):
                        return False
            return True
        for i in range(n):
            if col[i]==-1:
                if not CheckDFS(i,1):
                    return False
        return True

######################### BFS ###############################

from collections import deque
class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        # code here
        n=len(adj)
        col=[-1]*n
        def bfs(node,colour):
            q=deque()
            q.append(node)
            col[node]=colour
            while q:
                u=q.popleft()
                for v in adj[u]:
                    if col[u]==col[v]:
                        return False
                    elif col[v]==-1:
                        col[v]=1-col[u]
                        q.append(v)
            return True
        
        for i in range(n):
            if col[i]==-1:
                if not bfs(i,1):
                    return False
        return True
                