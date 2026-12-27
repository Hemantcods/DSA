class Solution:
    def bellmanFord(self, V: int, edges: list[list[int]], src: int) -> list[int]:
        res=[10**8]*V
        res[src]=0
        for count in range(1,V):
            for u,v,w in edges:
                if res[u]!=10**8 and res[u]+w<res[v]:
                    res[v]=res[u]+w
        # -ve cycle detect
        for u,v,w in edges:
                if res[u]!=10**8 and res[u]+w<res[v]:
                    return [-1]
        return res