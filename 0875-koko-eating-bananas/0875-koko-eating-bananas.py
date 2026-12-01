import math
class Solution:
    def solve(self,piles,mid):
        n=len(piles)
        total=0
        for i in range(n):
            total+=(math.ceil(piles[i]/mid))
        return total

    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        n=len(piles)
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
        