class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        n=len(nums1)
        m=len(nums2)
        left=n-1
        right=0
        while left>=0 and right<m:
            if nums1[left]==0:
                nums1[left],nums2[right]=nums2[right],nums1[left]
                left-=1
                right+=1
            else:
                break
        nums1.sort()
        