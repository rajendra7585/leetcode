from functools import lru_cache
class Solution:
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        @lru_cache(None)
        def solve(i):
            if i>=n:
                return 0
            take=nums[i]+solve(i+2)
            nott=solve(i+1)
            return max(take,nott)
        return solve(0)
            



        