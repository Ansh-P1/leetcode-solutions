class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        n = len(nums1) - len(nums2)
        a =0
        for i in range (n,len(nums1)):
            nums1[i] = nums2[a]
            a += 1
        nums1.sort()