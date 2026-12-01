from functools import lru_cache
class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        n=len(triangle)
        @lru_cache(None)
        def solve(i,j):
            if i==n-1:
                return triangle[i][j]
            if i>=n:
                return float('inf')
            left=triangle[i][j]+solve(i+1,j+1)
            right=triangle[i][j]+solve(i+1,j)
            return min(left,right)
        return solve(0,0)
        