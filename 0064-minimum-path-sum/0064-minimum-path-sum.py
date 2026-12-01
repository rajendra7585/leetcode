from functools import lru_cache
class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        n=len(grid)
        m=len(grid[0])
        @lru_cache(None)
        def solve(i,j):
            if i==n-1 and j==m-1:
                return grid[i][j]
            if i>=n or j>=m:
                return float('inf')
            
            right=grid[i][j]+solve(i,j+1)
            left=grid[i][j]+solve(i+1,j)
            return min(left,right)
        return solve(0,0)
        