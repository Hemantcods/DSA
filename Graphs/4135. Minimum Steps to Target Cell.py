class Solution:
    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
        m,n=len(grid),len(grid[0])
        tr,tc=target
        # Start Positon finding
        startPos=set()
        for i in range(n):
            if grid[0][i]&1:
                startPos.add((0,i))
        for i in range(m):
            if grid[i][n-1]&2:
                startPos.add((i,n-1))
        for i in range(n):
            if grid[m-1][i]&4:
                startPos.add((m-1,i))
        for i in range(m):
            if grid[i][0]&8:
                startPos.add((i,0))
        if len(startPos)==0:
            return -1
        q=deque()
        directions = [
            (-1, 0, 1),
            (0, 1, 2),
            (1, 0, 4),
            (0, -1, 8)]
        visited=set(startPos)
        for sr,sc in startPos:
            q.append((sr,sc,1))
        while q:
            r,c,dis=q.popleft()
            if (r,c)==(tr,tc):
                return dis
            for dr,dc,bit in directions:
                if grid[r][c]&bit:
                    nr,nc=r+dr,c+dc
                    if 0<=nr<m and 0<=nc<n:
                        if (nr,nc) not in visited:
                            visited.add((nr,nc))
                            q.append((nr,nc,dis+1))
        return -1
            
