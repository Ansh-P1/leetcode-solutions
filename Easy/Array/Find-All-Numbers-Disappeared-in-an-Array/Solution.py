class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n = len(nums)
        seen = set()
        for x in range(1,n+1):
            seen.add(x)
        
        for y in nums:
            if y in seen:
                seen.remove(y)
            else:
                continue

        ans =[]
        for x in seen:
            ans.append(x)
        
        return ans
