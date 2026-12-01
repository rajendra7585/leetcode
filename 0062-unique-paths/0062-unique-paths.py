from functools import lru_cache
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        @lru_cache(None)
        def solve(i,j):
            if i==n-1 and j==m-1:
                return 1
            if i>=n or j>=m:
                return 0
            right=solve(i,j+1)
            left=solve(i+1,j)
            return right+left
        return solve(0,0)
        