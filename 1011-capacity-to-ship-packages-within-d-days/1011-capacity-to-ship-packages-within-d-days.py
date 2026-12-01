class Solution:
    def solve(self,arr,days,mid):
        n=len(arr)
        d=1
        load=0
        for i in range(n):
            if load+arr[i]>mid:
                d+=1
                load=arr[i]
            else:
                load+=arr[i]
        return d<=days
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        n=len(weights)
        low=max(weights)
        high=sum(weights)
        while(low<=high):
            mid=(low+high)//2
            if self.solve(weights,days,mid):
                high=mid-1
            else:
                low=mid+1
        return low
        