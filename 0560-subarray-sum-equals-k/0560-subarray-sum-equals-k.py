class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        m={0:1}
        n=len(nums)
        s=0
        count=0
        for i in range(n):
            s+=nums[i]
            rem=s-k
            if rem in m:
                count+=m[rem]
            m[s]=m.get(s,0)+1
        return count
                
        
        