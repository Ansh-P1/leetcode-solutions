class Solution:
    def getConcatenation(self, nums: list[int]) -> list[int]:
        n = len(nums)
        ans =[]
        for x in range(2):
            for y in nums:
                ans.append(y)
        
        return ans