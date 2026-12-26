class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        seen = set()
        pos =0
        for i,x in enumerate (nums):
            if x in seen:
                continue
            else:
                seen.add(x)
                nums[i], nums[pos] = nums[pos],nums[i]
                pos += 1
        return pos