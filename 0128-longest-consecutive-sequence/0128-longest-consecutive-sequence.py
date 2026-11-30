class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        n=len(nums)
        s=set(nums)
        maxi=0
        for i in s:
            count=0
            if i-1 not in s:
                count=1
                x=i

                while x+1 in s:
                    count+=1
                    x+=1
            maxi=max(maxi,count)
        return maxi


        