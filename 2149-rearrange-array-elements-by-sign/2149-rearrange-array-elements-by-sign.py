class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        n=len(nums)
        k=0
        j=1
        temp=[0]*(n)
        for i in range(n):
            if nums[i]>0:
                temp[k]=nums[i]
                k+=2
                    
            
            else:
                temp[j]=nums[i]
                j+=2
                    

            
        return temp
        