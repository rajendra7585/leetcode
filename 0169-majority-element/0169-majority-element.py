class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        cnt=0
        n=len(nums)
        el=0
        for i in range(n):
            if cnt==0:
                cnt=1
                el=nums[i]
            elif nums[i]==el:
                cnt+=1
            else :
                cnt-=1
        return el

        