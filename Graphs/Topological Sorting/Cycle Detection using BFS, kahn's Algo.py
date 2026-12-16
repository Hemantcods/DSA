from queue import Queue as queue
class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        # code here
        n=len(adj)
        q=queue()
        indegree=[0]*n
        for u in range(n):
            for v in adj[u]:
                indegree[v]+=1
        count=0
        for i in range(n):
            if indegree[i]==0:
                q.put(i)
        while not q.empty():
            cur=q.get()
            count+=1
            for v in adj[cur]:
                indegree[v]-=1
                if indegree[v]==0:
                    q.put(v)
        return count!=n