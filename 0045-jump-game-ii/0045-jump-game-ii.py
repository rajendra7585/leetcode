class Solution:
    def jump(self, nums: list[int]) -> int:
        n=len(nums)
        farthest=0
        jump=0
        curr=0
        if n<=1:
            return 0
        for i in range(n):
            
            if i+nums[i]>farthest:
                farthest=i+nums[i]
            if i==curr:
                curr=farthest
                


                jump+=1
            if curr>=n-1:
                break
        return jump
        