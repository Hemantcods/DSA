class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        def topoSort(adj,deg):
            q=[]
            for i in range(len(adj)):
                if deg[i]==0:
                    q.append(i)
            res=[]
            while q:
                u=q.pop(0)
                res.append(u)
                for v in adj[u]:
                    deg[v]-=1
                    if deg[v]==0:
                        q.append(v)
            if len(res)==len(adj):
                return res
            return []
        # assigned own group to non assigned
        for i in range(n):
            if group[i]==-1:
                group[i]=m
                m+=1
        adjItem=[[]for _ in range(n)]
        degItem=[0]*n
        adjGroup=[[]for _ in range(m)]
        degGroup=[0]*m
        for i in range(n):
            for prev in beforeItems[i]:
                # prev comes before i
                # prev --> i 
                if group[i]==group[prev]:
                    adjItem[prev].append(i)
                    degItem[i]+=1
                if group[i]!=group[prev]:
                    adjGroup[group[prev]].append(group[i])
                    degGroup[group[i]]+=1
        # Topology Sort
        itemOrder=topoSort(adjItem,degItem)
        groupOrder=topoSort(adjGroup,degGroup)

        grpToItm=defaultdict(list)
        for item in itemOrder:
            itemGrp=group[item]
            grpToItm[itemGrp].append(item)
        res=[]
        for grp in groupOrder:
            for i in grpToItm[grp]:
                res.append(i)
        return res

                