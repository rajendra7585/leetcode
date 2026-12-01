from functools import lru_cache
class Solution:
    
    @lru_cache(None)    
    def climbStairs(self, n: int) -> int:
        if n<=1:
            return 1
        if n==2:
            return 2
        one=self.climbStairs(n-1)
        two=self.climbStairs(n-2)
        return one+two

        

        