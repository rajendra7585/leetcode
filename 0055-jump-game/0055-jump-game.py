class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n=len(nums)
        maxlen=0
        for i in range(n):
            if i>maxlen:
                return False
            maxlen=max(maxlen,i+nums[i])
        return True
        