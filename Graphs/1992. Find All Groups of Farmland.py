# DFS Approach

class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m,n=len(land),len(land[0])
        ans=[]
        def dfs(r,c):
            if r>m-1 or r<0 or c<0 or c>n-1 or not land[r][c]:
                return 
            land[r][c]=0
            nonlocal max_r,max_c
            max_r=max(max_r,r)
            max_c=max(max_c,c)
            dfs(r+1,c)
            dfs(r,c+1)
            dfs(r-1,c)
            dfs(r,c-1)
        for r in range(m):
            for c in range(n):
                if land[r][c]:
                    max_r,max_c=r,c
                    dfs(r,c)
                    ans.append([r,c,max_r,max_c])
        return ans 

# Direct moving to corener beacuse farnland are always perfect rectangle
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m,n=len(land),len(land[0])
        ans=[]
        for r in range(m):
            for c in range(n):
                if land[r][c]:
                    # all the way right to find the column of rectangele
                    c2=c
                    while c2<n and land[r][c2]:
                        c2+=1
                    c2-=1
                    r2=r
                    while r2<m and land[r2][c]:
                        r2+=1
                    r2-=1
                    ans.append([r,c,r2,c2])
                    # mark all as visited
                    for r1 in range(r,r2+1):
                        for c1 in range(c,c2+1):
                            land[r1][c1]=0
        return ans 
