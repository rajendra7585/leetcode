from functools import lru_cache
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        n=len(coins)
        @lru_cache(None)
        def solve(i,amt):
            if amt==0:
                return 0
            if i>=n:
                return float('inf')
            nott=solve(i+1,amt)
            take=float('inf')
            if amt>=coins[i]:
                take=1+solve(i,amt-coins[i])
            return min(nott,take)
        ans=solve(0,amount)
        if ans!=float('inf'):
            return ans
        else:
            return -1
        

        