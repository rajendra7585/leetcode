import math
class Solution:
    def solve(self,piles,mid):
        totalh=0
        n=len(piles)
        for i in range(n):
            totalh+=(math.ceil(piles[i]/mid))
        return totalh
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        low=1
        high=max(piles)
        while(low<=high):
            mid=(low+high)//2
            totalh=self.solve(piles,mid)
            if totalh<=h:
                high=mid-1
            else:
                low=mid+1
        return low
        