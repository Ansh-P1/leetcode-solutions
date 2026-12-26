class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n = len(nums)
        sum = (n*(n+1))//2
        total =0
        for x in nums:
            total += x

        return sum - total