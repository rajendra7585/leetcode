class Solution:
    def solve(self,nums,k,mid):
        n=len(nums)
        p=1
        s=0
        for i in range(n):
            if s+nums[i]<=mid:
                s+=nums[i]
            else:
                p+=1
                s=nums[i]
        return p<=k
    def splitArray(self, nums: list[int], k: int) -> int:
        n=len(nums)
        low=max(nums)
        high=sum(nums)
        while low<=high:
            mid=(low+high)//2
            if self.solve(nums,k,mid):
                high=mid-1
            else:
                low=mid+1
        return high+1

        