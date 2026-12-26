class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        max_count = 0
        count =0
        for x in nums:
            if x == 1:
                count = count +1
                max_count = max(count,max_count)
            else: count =0
        return max_count