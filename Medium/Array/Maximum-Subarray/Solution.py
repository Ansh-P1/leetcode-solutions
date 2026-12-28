class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        curr = nums[0]
        best = nums[0]

        for x in nums[1:]:
            curr = max(x,curr+x)
            best = max(curr,best)
        
        return best

        