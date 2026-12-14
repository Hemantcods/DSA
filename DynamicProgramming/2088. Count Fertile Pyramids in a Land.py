
# Recurssive dp aproach
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m,n=len(grid),len(grid[0])
        dp_up=[[-1]*n for _ in range(m)]
        dp_down=[[-1]*n for _ in range(m)]
        count=0
        def solve(r,c):
            # outside the grid
            if r>=m or c<0 or c>=n:
                return 0
            if grid[r][c]==0:
                return 0
            if r==m-1:
                return 1
            if dp_down[r][c]!=-1:
                return dp_down[r][c]
            dp_down[r][c]=1+min(solve(r+1,c),solve(r+1,c-1),solve(r+1,c+1))
            return dp_down[r][c]
        def solve_inverse(r,c):
            if c<0 or c>=n:
                return 0
            if grid[r][c]==0:
                return 0
            if r==0:
                return 1
            if dp_up[r][c]!=-1:
                return dp_up[r][c]
            dp_up[r][c]=1+min(solve_inverse(r-1,c),solve_inverse(r-1,c+1),solve_inverse(r-1,c-1))
            return dp_up[r][c]
        for i in range(m):
            for j in range(n):
                count+=max(0,solve(i,j)-1)
                count+=max(0,solve_inverse(i,j)-1)
        return count

# Bottom Up

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m,n=len(grid),len(grid[0])
        dp_down=[[0]*n for _ in range(m)]
        dp_up=[[0]*n for _ in range(m)]
        count=0
        # prefill for r==m-1
        # prefill for dp_up r==0
        for c in range(n):
            dp_down[m-1][c]=grid[m-1][c]
            dp_up[0][c]=grid[0][c]
        for r in range(m-2,-1,-1):
            for c in range(n):
                if grid[r][c]:
                    left=dp_down[r+1][c-1] if c>0 else 0
                    right=dp_down[r+1][c+1] if c<n-1 else 0
                    middle=dp_down[r+1][c]
                    dp_down[r][c]=1+min(left,right,middle)
                    count+=max(0,dp_down[r][c]-1)
        for r in range(1,m):
            for c in range(n):
                if grid[r][c]:
                    left=dp_up[r-1][c-1] if c>0 else 0
                    right=dp_up[r-1][c+1] if c<n-1 else 0
                    middle=dp_up[r-1][c]
                    dp_up[r][c]=1+min(left,right,middle)
                    count+=max(0,dp_up[r][c]-1)
        
        return count


# Clever Solution using only previous dp row
class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count(G: list[list[int]]) -> int:
            ans, prv = 0, [0] * len(G[0])
            for row in G:
                cur = row[:]
                for c in range(1, len(row) - 1):
                    if row[c]:
                        above = min(prv[c - 1], prv[c], prv[c + 1])
                        cur[c] += above
                        ans += above
                prv = cur

            return ans

        return count(grid) + count(grid[::-1])

