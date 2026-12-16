class Solution:
    def canFinish(self, n: int, prerequisites: list[list[int]]) -> bool:
        adj = defaultdict(list)
        indegree=[0]*n
        for u, v in prerequisites:
            adj[v].append(u)
            indegree[u]+=1
        def topologicalSortCheck():
            q=deque()
            count=0
            for i in range(n):
                if indegree[i]==0:
                    q.append(i)
            while q:
                u=q.popleft()
                count+=1
                for v in adj[u]:
                    indegree[v]-=1
                    if indegree[v]==0:
                        q.append(v)
            return count==n
        return topologicalSortCheck()

######################## DFS################################
# 

class Solution:
    def canFinish(self, n: int, prerequisites: list[list[int]]) -> bool:
        adj = defaultdict(list)
        visited=[False]*n
        inRecurssion=[False]*n
        for v,u in prerequisites:
            adj[u].append(v)
        def isCycle(u):
            visited[u]=True
            inRecurssion[u]=True
            for v in adj[u]:
                if not visited[v] and isCycle(v):
                    return True
                elif inRecurssion[v]:
                    return True
            inRecurssion[u]=False
            return False
        for i in range(n):
            if not visited[i] and isCycle(i):
                return False
        return True