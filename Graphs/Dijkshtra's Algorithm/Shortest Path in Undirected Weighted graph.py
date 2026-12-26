import heapq
class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        # code here
        n=len(adj)
        parent=[i for i in range(n+1)]
        queue=[]
        res=[float('inf')]* (n+1)
        heapq.heappush(queue,[0,src])
        res[src]=0
        while queue:
            d,node=heapq.heappop(queue)
            for v,wt in adj[node-1]:
                if d > res[node]:
                    continue
                if d+wt<=res[v]:
                    heapq.heappush(queue,[d+wt,v])
                    parent[v]=node
                    res[v]=d+wt
        ans=[src]
        if res[dest]==float('inf'):
            return [-1]
        while parent[dest]!=dest:
            ans.append(dest)
            dest=parent[dest]
        return ans[::-1]