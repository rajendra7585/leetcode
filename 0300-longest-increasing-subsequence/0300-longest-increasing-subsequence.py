from bisect import bisect_left

class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        temp = []

        for num in nums:
            idx = bisect_left(temp, num)

            if idx == len(temp):
                temp.append(num)
            else:
                temp[idx] = num

        return len(temp)