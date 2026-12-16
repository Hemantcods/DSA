import queue
class Solution:
    def TopologicalSort(self,n,adj):
        visited=[False]*n
        st=[]
        def dfs(u):
            visited[u]=True
            for v in adj[u]:
                if not visited[v]:
                    dfs(v)
            st.append(u)
        for i in range(n):
            if not visited[i]:
                dfs(i)
        res=[]
        while st:
            res.append(st.pop())
        return res
    # Topological Soring in BFS(Kahn's Algorithm)
    def KahnsAlgBFS(self,n,adj):
        indegree=[0]*n
        for u in adj.keys():
            for v in adj[u]:
                indegree[v]+=1
        q = queue.Queue(maxsize=n)
        for i in range(n):
            if indegree[i]==0:
                q.put(i)
                
        # Simple BFS
        res=[]
        while q:
             cur=q.get()
             res.append(cur)
             for v in adj[cur]:
                 indegree[v]-=1
                 if indegree[v]==0:
                     q.put(v)
if __name__ == "__main__":
    # Example DAG: 5 -> 2 -> 3 -> 1, also 5 -> 0, 4 -> 0, 4 -> 1
    n = 6
    edges = [(5, 2), (5, 0), (4, 0), (4, 1), (2, 3), (3, 1)]
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)

    order = Solution().TopologicalSort(n, adj)
    print("Topological order:", order)

    # Verify: every edge must point forward in the returned order
    pos = {node: i for i, node in enumerate(order)}
    assert len(order) == n
    assert all(pos[u] < pos[v] for u, v in edges), "Not a valid topological order"
    print("All edges point forward -> valid topological sort")

    
    
                