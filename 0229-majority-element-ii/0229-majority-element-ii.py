class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        c1=0
        c2=0
        el1=float('-inf')
        el2=float('-inf')
        n=len(nums)
        for i in range(n):
            if c1==0 and nums[i]!=el2:
                c1=1
                el1=nums[i]
            elif c2==0 and nums[i]!=el1:
                c2=1
                el2=nums[i]
            elif nums[i]==el1:
                c1+=1
            elif nums[i]==el2:
                c2+=1
            else:
                c1-=1
                c2-=1
        ans=[]
        count1=0
        count2=0
        for i in range(n):
            if nums[i]==el1:
                count1+=1
            if nums[i]==el2:
                count2+=1
        if count1>n/3:
            ans.append(el1)
        if count2>n/3:
            ans.append(el2)
        return ans

            
        
        