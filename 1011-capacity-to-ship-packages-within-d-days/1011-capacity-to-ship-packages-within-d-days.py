class Solution:
    def solve(self,weights,d,mid):
        n=len(weights)
        days=1
        load=0
        for i in range(n):
            if load + weights[i]>mid:
                days+=1
                load=weights[i]
            else:
                load+=weights[i]
        return days<=d
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        n=len(weights)
        low=max(weights)
        high=sum(weights)
        while low<=high:
            mid=(low+high)//2
            if self.solve(weights,days,mid):
                high=mid-1
            else:
                low=mid+1
        return low
        