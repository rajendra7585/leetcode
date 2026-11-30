class Solution:
    def trap(self, height: list[int]) -> int:
        n=len(height)
        pge=[0]*(n+1)
        nge=[0]*(n+1)
        maxi=height[0]
        nge[n-1]=-1
        pge[0]=-1
        for i in range(1,n):
            pge[i]=maxi
            maxi=max(height[i],maxi)
        maxi=height[n-1]
        for i in range(n-2,-1,-1):
            nge[i]=maxi
            maxi=max(height[i],maxi)
        curr=[0]*(n)
        sum=0
        for i in range(1,n-1):
            curr[i]=min(pge[i],nge[i])
            if height[i]<curr[i]:
                sum+=(curr[i]-height[i])
        return sum




        