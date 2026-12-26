class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        can = 0
        votes = 0
        for x in nums:
            if votes == 0:
                can = x
            if x == can:
                votes += 1
            else:
                votes -= 1
        return can