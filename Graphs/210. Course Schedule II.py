class Solution:
    def findOrder(self, n: int, prerequisites: list[list[int]]) -> list[int]:
        adj = defaultdict(list)
        indegree=[0]*n
        for u, v in prerequisites:
            adj[v].append(u)
            indegree[u]+=1
        ans=[]
        def topologicalSortCheck():
            q=deque()
            count=0
            for i in range(n):
                if indegree[i]==0:
                    q.append(i)
            while q:
                u=q.popleft()
                count+=1
                ans.append(u)
                for v in adj[u]:
                    indegree[v]-=1
                    if indegree[v]==0:
                        q.append(v)
            if count!=n:
                return []
            return ans
        return topologicalSortCheck()


# DFS
# 
class Solution:
    def findOrder(self, n: int, prerequisites: list[list[int]]) -> list[int]:
        # DFS Approach
        adj = defaultdict(list)
        stack=[]
        visited=[False]*n
        inRecurssion=[False]*n
        for v,u in prerequisites:
            adj[u].append(v)
        def isCycleDFS(u):
            visited[u]=True
            inRecurssion[u]=True
            for v in adj[u]:
                if not visited[v] and isCycleDFS(v):
                    return True
                elif inRecurssion[v]:
                    return True
            stack.append(u)
            inRecurssion[u]=False
            return False
        for i in range(n):
            if not visited[i] and isCycleDFS(i):
                return []
        return stack[::-1]