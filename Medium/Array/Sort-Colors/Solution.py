class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        list1 = [0,0,0]
        for x in nums:
            list1[x] += 1
        
        i=0
        for y in range(3):
            for z in range(list1[y]):
                nums[i] =y
                i+=1
