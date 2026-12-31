class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        adj=defaultdict(list)
        n=len(edges)
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        for i in range(n+1):
            if len(adj[i+1])==n:
                return i+1
        

# Simply
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        first_edge, second_edge=edges[0],edges[1]

        return first_edge[0] if first_edge[0] in second_edge else first_edge[1]
        
        