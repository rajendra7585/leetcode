from functools import lru_cache
class Solution:
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        if n==1:
            return nums[0]
        @lru_cache(None)
        def solve(i,end):
            if i>end:
                return 0
            one=nums[i]+solve(i+2,end)
            two=solve(i+1,end)
            return max(one,two)
        return max(solve(0,n-2),solve(1,n-1))

        