class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        pos =0
        for i,x in enumerate(nums):
            if x != val:
                nums[pos],nums[i] = nums[i],nums[pos]
                pos += 1
        return pos
        