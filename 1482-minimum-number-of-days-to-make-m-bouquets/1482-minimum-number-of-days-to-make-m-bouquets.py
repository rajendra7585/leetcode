class Solution:
    def solve(self,bloomDay,mid,m,k):
        cnt=0
        b=0
        n=len(bloomDay)
        for i in range(n):
            if bloomDay[i]<=mid:
                cnt+=1
            else:
                b+=(cnt//k)
                cnt=0
        b+=(cnt//k)
        return b>=m
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        n=len(bloomDay)
        if m*k>n:
            return -1
        low=min(bloomDay)
        high=max(bloomDay)
        while low<=high:
            mid=(low+high)//2
            if self.solve(bloomDay,mid,m,k):
                high=mid-1
            else:
                low=mid+1
        return low
        