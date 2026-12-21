from collections import deque
class Solution:
    def dijkstra(self, adj: list[list[list[int]]], source: int) -> list[int]:
        n=len(adj)
        queue=[]
        result=[float('inf')]*n
        result[source]=0
        heapq.heappush(queue,[0,source])
        while queue:
            d,node=heapq.heappop(queue)
            for v,wt in adj[node]:
                if d+wt<result[v]:
                    result[v]=d+wt
                    heapq.heappush(queue,[d+wt,v])
        
        return result