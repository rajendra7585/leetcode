class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        n=len(nums)
        idx=-1
        for i in range(n):
            if nums[i]==0:
                idx=i
                break
        i=idx
        j=idx+1
        if idx!=-1:
            
            while(j<n):
                
                if nums[j]!=0:
                    
                    nums[i],nums[j]=nums[j],nums[i]
                    i+=1
                    j+=1
                else:
                    j+=1
            
            
        